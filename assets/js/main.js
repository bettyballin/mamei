/* MAMEI Elektronik – main.js
   Kein Tracking, keine externen Dienste. Nur: Menü, Scroll-Effekte, Öffnungsstatus, Formulare. */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Lesefortschritt beim Scrollen (Linie unter der Kopfzeile) ---------- */
  var header = document.querySelector(".site-header");
  if (header) {
    var bar = document.createElement("div");
    bar.className = "scroll-progress";
    bar.setAttribute("aria-hidden", "true");
    header.appendChild(bar);
    var ticking = false;
    var onScroll = function () {
      ticking = false;
      var y = window.scrollY, max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.setProperty("--scroll", max > 0 ? Math.min(1, y / max).toFixed(4) : "0");
    };
    var requestTick = function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } };
    onScroll();
    window.addEventListener("scroll", requestTick, { passive: true });
    window.addEventListener("resize", requestTick, { passive: true });
  }

  /* ---------- Einblenden beim Scrollen ----------
     Nur Elemente, die beim Laden unterhalb des sichtbaren Bereichs liegen, werden versteckt –
     so flackert nichts und der erste Bildschirm ist sofort da. Elemente, die gemeinsam
     ins Bild kommen, erscheinen leicht versetzt nacheinander.
     Die randlosen Flächen selbst (dunkle Hälfte, farbige Bänder) bleiben stehen, nur ihr Inhalt
     bewegt sich; das randlose Teamfoto blendet ohne Versatz ein. */
  if (!reduceMotion && "IntersectionObserver" in window) {
    var REVEAL = [
      [".section-heading, .about-panel, .ablauf-title, .svc-list, .price-note, .about-copy, .follow-copy, .follow-actions", ""],
      [".service-card, .photo-card, .detail-card, .price-card, .step, .faq details, .contact-card", ""],
      [".split > .panel-dark > *, .split > form.panel", ""],
      [".about-grid > .offer-image", "reveal-fade"]
    ];
    var STAGGER = 90, MAX_STAGGER = 4;
    var cleanup = function (el) {
      el.classList.remove("reveal", "reveal-fade", "is-revealed");
      el.style.removeProperty("--reveal-delay");
    };
    var io = new IntersectionObserver(function (entries) {
      var visible = entries.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      visible.sort(function (a, b) {
        var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        return (ra.top - rb.top) || (ra.left - rb.left);
      });
      visible.forEach(function (el, i) {
        io.unobserve(el);
        var delay = Math.min(i, MAX_STAGGER) * STAGGER;
        el.style.setProperty("--reveal-delay", delay + "ms");
        el.classList.add("is-revealed");
        var done = function (e) {
          if (e && (e.target !== el || e.propertyName !== "transform")) return;
          el.removeEventListener("transitionend", done);
          cleanup(el);
        };
        el.addEventListener("transitionend", done);
        setTimeout(done, delay + 1200); // Fallback, falls transitionend ausbleibt
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0 });

    var vh = window.innerHeight;
    // Sprungziel aus der Adresse (z. B. index.html#service) nicht verschieben – sonst landet der Sprung 28 px daneben.
    var hashTarget = null;
    try { if (location.hash.length > 1) hashTarget = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) {}
    REVEAL.forEach(function (group) {
      document.querySelectorAll(group[0]).forEach(function (el) {
        if (hashTarget && el.contains(hashTarget)) return;
        if (el.classList.contains("reveal") || el.getBoundingClientRect().top < vh) return;
        el.classList.add("reveal");
        if (group[1]) el.classList.add(group[1]);
        io.observe(el);
      });
    });
  }

  /* ---------- Sprungziele in Vollbild-Abschnitten ----------
     Am Desktop zeigt die Startseite je Abschnitt genau einen Bildschirm (.screen im Stylesheet).
     Liegt ein Sprungziel mitten in so einem Abschnitt (z. B. #internet in „Womit wir dir helfen“),
     wird der ganze Abschnitt angefahren statt nur das Ziel – so steht wieder ein voller Bildschirm da. */
  var fullScreens = window.matchMedia("(min-width: 1041px) and (min-height: 710px)") /* wie im Stylesheet */;
  var screenFor = function (hash) {
    if (!fullScreens.matches || !hash || hash.length < 2) return null;
    var target = null;
    try { target = document.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) {}
    var screen = target && target.closest ? target.closest(".screen") : null;
    return screen && screen !== target ? screen : null;
  };
  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var link = e.target.closest ? e.target.closest("a[href*='#']") : null;
    if (!link || link.target === "_blank" || link.pathname !== location.pathname || link.search !== location.search) return;
    var screen = screenFor(link.hash);
    if (!screen) return;
    e.preventDefault();
    history.pushState(null, "", link.hash);
    screen.scrollIntoView();
  });
  var settleOnScreen = function () {
    var screen = screenFor(location.hash);
    if (screen) screen.scrollIntoView({ behavior: "instant" });
  };
  window.addEventListener("load", settleOnScreen);
  window.addEventListener("hashchange", settleOnScreen);

  /* ---------- Hero-Slideshow: 3 Bilder, Überblendung alle 5 s ---------- */
  var slides = document.querySelector("[data-slideshow]");
  if (slides) {
    var imgs = slides.querySelectorAll(".hero-image");
    var dots = document.querySelectorAll(".hero-dots button");
    var idx = 0, timer = null;
    var reduce = reduceMotion;
    var show = function (n) {
      idx = (n + imgs.length) % imgs.length;
      imgs.forEach(function (im, i) { im.classList.toggle("is-active", i === idx); });
      dots.forEach(function (d, i) { d.classList.toggle("is-active", i === idx); d.setAttribute("aria-selected", String(i === idx)); });
    };
    var start = function () { if (!reduce && !timer) timer = setInterval(function () { show(idx + 1); }, 5000); };
    var stop = function () { if (timer) { clearInterval(timer); timer = null; } };
    dots.forEach(function (d, i) { d.addEventListener("click", function () { show(i); stop(); start(); }); });
    var visual = slides.parentElement;
    visual.addEventListener("mouseenter", stop); visual.addEventListener("mouseleave", start);
    visual.addEventListener("focusin", stop); visual.addEventListener("focusout", start);
    document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
    start();
  }

  /* ---------- Mobiles Menü ---------- */
  var toggle = document.getElementById("menuToggle");
  var menu = document.getElementById("mobileMenu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Menü schließen" : "Menü öffnen");
    });
    menu.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { menu.classList.remove("is-open"); toggle.setAttribute("aria-expanded", "false"); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("is-open")) { menu.classList.remove("is-open"); toggle.setAttribute("aria-expanded", "false"); toggle.focus(); } });
  }

  /* ---------- Öffnungszeiten ----------
     0 = Sonntag … 6 = Samstag. Zeiten in Minuten ab Mitternacht. */
  var HOURS = {
    1: [[600, 720], [900, 1080]],  // Montag 10–12, 15–18
    2: [[900, 1080]],              // Dienstag 15–18
    3: [],                         // Mittwoch geschlossen
    4: [[900, 1080]],              // Donnerstag 15–18
    5: [[600, 720], [900, 1080]],  // Freitag 10–12, 15–18
    6: [[600, 780]],               // Samstag 10–13
    0: []                          // Sonntag geschlossen
  };
  var DAYS = ["Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag"];
  function fmt(m) { var h = Math.floor(m / 60), mm = m % 60; return (h < 10 ? "0" : "") + h + ":" + (mm < 10 ? "0" : "") + mm; }

  function openingStatus(now) {
    var day = now.getDay(), mins = now.getHours() * 60 + now.getMinutes();
    var slots = HOURS[day] || [];
    for (var i = 0; i < slots.length; i++) {
      if (mins >= slots[i][0] && mins < slots[i][1]) return { open: true, text: "Jetzt geöffnet · bis " + fmt(slots[i][1]) + " Uhr" };
      if (mins < slots[i][0]) return { open: false, text: "Geschlossen · öffnet heute um " + fmt(slots[i][0]) + " Uhr" };
    }
    for (var d = 1; d <= 7; d++) {
      var nd = (day + d) % 7, ns = HOURS[nd] || [];
      if (ns.length) return { open: false, text: "Geschlossen · öffnet " + (d === 1 ? "morgen" : "am " + DAYS[nd]) + " um " + fmt(ns[0][0]) + " Uhr" };
    }
    return { open: false, text: "Geschlossen" };
  }

  var now = new Date();
  var st = openingStatus(now);
  document.querySelectorAll("[data-open-status]").forEach(function (el) {
    var dot = el.querySelector(".status-dot"), txt = el.querySelector("[data-open-text]");
    if (dot) dot.classList.add(st.open ? "open" : "closed");
    if (txt) txt.textContent = st.text;
  });
  document.querySelectorAll(".hours [data-day]").forEach(function (el) {
    if (parseInt(el.getAttribute("data-day"), 10) === now.getDay()) el.classList.add("today");
  });

  /* ---------- Formulare: Zeitstempel + einfache Prüfung ---------- */
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    var ts = form.querySelector('input[name="ts"]');
    if (ts) ts.value = String(Date.now());
    form.addEventListener("submit", function (e) {
      var err = form.querySelector(".form-error");
      var consent = form.querySelector('input[name="consent"]');
      if (consent && !consent.checked) {
        e.preventDefault();
        if (err) { err.textContent = "Bitte bestätige den Datenschutzhinweis, damit wir deine Anfrage bearbeiten dürfen."; err.classList.add("is-visible"); }
        consent.focus();
        return;
      }
      var tel = form.querySelector('input[name="telefon"]');
      if (tel && tel.value.replace(/\D/g, "").length < 6) {
        e.preventDefault();
        if (err) { err.textContent = "Bitte gib eine Telefonnummer an, unter der wir dich erreichen können."; err.classList.add("is-visible"); }
        tel.focus();
        return;
      }
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = "Wird gesendet …"; }
    });
  });

  /* ---------- Fehlermeldung nach Rücksprung vom Server ---------- */
  if (/[?&]fehler=1/.test(location.search)) {
    var ferr = document.querySelector("form[data-validate] .form-error");
    if (ferr) { ferr.textContent = "Das hat leider nicht geklappt. Bitte prüfe deine Angaben oder ruf uns einfach an: 06654 9186 00."; ferr.classList.add("is-visible"); }
  }

  /* ---------- Aktuelles Jahr im Footer ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = String(now.getFullYear()); });
})();
