# -*- coding: utf-8 -*-
"""Erzeugt die statischen Seiten für mamei.de im Design 1 (helle Karte, Inter, Schieferblau)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://mamei.de"
PHONE_DISPLAY = "06654 9186 00"
PHONE_TEL = "+496654918600"
MAIL = "info@mamei.de"
# Telekom-Terminbuchung: Direktlink in die Terminvereinbarung des Shops (vpnr = Partnernummer von MAMEI).
# Alternative mit einem Klick mehr: die Shopseite https://shopseite.telekom.de/sued-west/gersfeld/ursinusstr-13
BOOKING_PORTAL = "https://www.telekom.de/telekom-shops/terminvereinbarung/#/service-selection?customertype=pk&vpnr=4000616182"
SHOP_PAGE = "https://shopseite.telekom.de/sued-west/gersfeld/ursinusstr-13"
WHATSAPP = "https://wa.me/496654918600?text=Hallo%20MAMEI%2C%20ich%20habe%20eine%20Frage%3A%20"
FACEBOOK = "https://www.facebook.com/mameielektronik"
INSTAGRAM = "https://www.instagram.com/mameielektronik/"
WA_DISPLAY = "06654 918600"
# WhatsApp-Kanal: Link aus WhatsApp kopieren (Kanal öffnen → Kanalname antippen → „Link kopieren“),
# Form https://whatsapp.com/channel/… Solange leer, zeigt der Bereich „Folge uns“ nur Facebook und Instagram.
WHATSAPP_CHANNEL = "https://whatsapp.com/channel/0029Vb69ZV2CRs1j649OdJ2Q"
# Seite „Services & Preise“ (services.html): Die Preise in PRICES stammen aus dem alten Brodos-Shop und sind
# nicht aktuell. Erst auf True setzen, wenn die aktuelle Preisliste eingetragen ist – dann wird die Seite
# gebaut und in Menü, Footer und Hero-Leiste verlinkt (zusätzlich wieder in sitemap.xml eintragen).
SERVICES_LIVE = False
SERVICES_HREF = "services.html" if SERVICES_LIVE else "#services"
BOOKING = BOOKING_PORTAL
EXT = 'target="_blank" rel="noopener noreferrer"'

I = {
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6.2 6.2l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-7.6 7-12.5A7 7 0 0 0 5 9.5C5 14.4 12 22 12 22z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>',
 "keypad": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2"/><rect x="8.6" y="5" width="6.8" height="3.6" rx=".6"/><path d="M9.2 11.8h.01M12 11.8h.01M14.8 11.8h.01M9.2 15h.01M12 15h.01M14.8 15h.01M9.2 18.2h.01M12 18.2h.01M14.8 18.2h.01" stroke-linecap="round" stroke-width="2.2"/></svg>',
 "mobile": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2"/><path d="M10 18.5h4"/></svg>',
 "wifi": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 8.5a14 14 0 0 1 19 0M5.5 12a9.5 9.5 0 0 1 13 0M8.8 15.5a4.7 4.7 0 0 1 6.4 0"/><circle cx="12" cy="19" r=".8"/></svg>',
 "tool": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 6.5a5 5 0 0 0-6.8 6.8L3 18l3 3 4.7-4.7a5 5 0 0 0 6.8-6.8l-3 3-3-3 3-3Z"/></svg>',
 "home": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
 "hammer": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 12 3.5 23.5"/><path d="m14 2 8 8-3.5 3.5L10.5 5.5z"/><path d="M19 7l2-2"/></svg>',
 "whatsapp": '<svg viewBox="112 96 820 820" aria-hidden="true"><path d="M522 141C320.419 141 157 304.419 157 506C157 572.322 174.689 634.507 205.606 688.101L157 871L346.617 826.173C398.664 854.744 458.429 871 522 871C723.581 871 887 707.581 887 506C887 304.419 723.581 141 522 141ZM522 805.624C460.998 805.624 404.254 787.388 356.919 756.079L244.891 784.61L276.314 677.536C242.322 628.944 222.376 569.801 222.376 506C222.376 340.52 356.52 206.376 522 206.376C687.48 206.376 821.624 340.52 821.624 506C821.624 671.48 687.48 805.624 522 805.624Z"/><path d="M607.527 554.187L695.836 595.825C699.892 597.737 702.488 601.847 702.123 606.315C701.163 617.934 696.506 641.226 675.626 662.099C616.692 721.033 510.876 654.36 506.577 651.778C480.554 637.799 455.815 619.09 432.374 595.642C408.933 572.201 390.217 547.462 376.238 521.439C373.656 517.14 306.983 411.317 365.917 352.39C386.796 331.51 410.082 326.853 421.701 325.893C426.169 325.528 430.279 328.124 432.192 332.18L473.829 420.489C475.802 424.667 474.937 429.635 471.666 432.899L440.627 463.938C433.915 470.65 431.942 481.1 436.565 489.393C447.887 509.705 463.115 529.259 480.764 547.252C498.757 564.894 518.318 580.129 538.623 591.451C546.917 596.075 557.366 594.108 564.078 587.389L595.117 556.35C598.381 553.086 603.35 552.221 607.527 554.187Z"/></svg>',
 "router": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="12.5" width="17" height="8" rx="2"/><path d="M12 16.5h.01"/><path d="M9 9.2a4.3 4.3 0 0 1 6 0M6.6 6.8a7.7 7.7 0 0 1 10.8 0"/><path d="M12 11.6v.9"/></svg>',
 "repair": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="2.5" width="11" height="19" rx="2"/><path d="M13.6 5.5 10.4 9l3.4 2-3.4 3.6"/><path d="M12 18.4h.01"/></svg>',
 "care": '<svg viewBox="0 0 24 24" aria-hidden="true"><g transform="translate(7.4 .4) scale(.47)"><circle cx="12" cy="12" r="3" vector-effect="non-scaling-stroke"/><path vector-effect="non-scaling-stroke" d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></g><path d="M2.5 15h3.2l4.6 1.4h3.2a1.4 1.4 0 0 1 0 2.8H9.8"/><path d="M5.7 20.2l2.6 1h6.2l6.3-4.3a1.5 1.5 0 0 0-1.9-2.3l-3.6 2.3"/></svg>',
 "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21.5v-8h2.7l.4-3.2h-3.1V8.3c0-.9.3-1.6 1.6-1.6h1.7V3.9a22 22 0 0 0-2.5-.1c-2.5 0-4.2 1.5-4.2 4.3v2.2H7.4v3.2h2.7v8z"/></svg>',
 "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6"/></svg>',
 "helmet": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17.5h18a1 1 0 0 1 1 1v.5a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-.5a1 1 0 0 1 1-1z"/><path d="M4.5 17.5V14a7.5 7.5 0 0 1 5-7.1M19.5 17.5V14a7.5 7.5 0 0 0-5-7.1"/><path d="M9.5 11V5.5a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1V11"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
}

def head(title, desc, fname, extra="", noindex=False):
    canonical = SITE + ("/" if fname == "index.html" else "/" + fname)
    robots = "noindex,follow" if noindex else "index,follow"
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#f6f5fb">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="MAMEI Elektronik">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="assets/img/favicon.png" sizes="128x128" type="image/png">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
  <link rel="preload" href="assets/fonts/PlusJakartaSans-Variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/style.css">
{extra}</head>
<body>
  <a class="skip" href="#inhalt">Zum Inhalt springen</a>
"""

def header(current=""):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    svc_nav = nav("services.html", "Services", "services") if SERVICES_LIVE else nav("index.html#service", "Service", "service")
    svc_mobile = '\n      <a href="services.html">Services &amp; Preise</a>' if SERVICES_LIVE else ""
    return f"""  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html" aria-label="MAMEI Elektronik – Startseite">
        <img class="header-mascot" src="assets/img/mamei-maennchen.png" alt="" width="50" height="50">
        <span class="brand-text">
          <span class="brand-name">MAMEI<span>Elektronik</span></span>
          <span class="brand-subtitle">Handy · Tarife · Service</span>
        </span>
      </a>
      <div class="partner-badge" title="Offizieller Telekom Partner Shop">
        <img src="assets/img/telekom-partner.png" width="44" height="44" alt="Telekom Partner">
        <span>Telekom<br>Partner Shop</span>
      </div>
      <nav class="desktop-nav" aria-label="Hauptnavigation">
        {nav("index.html#mobilfunk", "Mobilfunk", "mobilfunk")}
        {nav("index.html#internet", "Internet", "internet")}
        {svc_nav}
        {nav("baumontage.html", "Baumontage", "baumontage")}
        {nav("index.html#ueber-uns", "Über uns", "ueber")}
        {nav("index.html#kontakt", "Kontakt", "kontakt")}
      </nav>
      <div class="header-actions">
        <a class="header-phone" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a>
        <a class="button button-primary" href="{BOOKING}" {EXT}>{I["cal"]} Termin buchen</a>
        <button class="icon-button menu-toggle" id="menuToggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="mobileMenu">{I["menu"]}</button>
      </div>
    </div>
    <nav class="mobile-menu wrap" id="mobileMenu" aria-label="Mobile Navigation">
      <a href="index.html#leistungen">Leistungen</a>{svc_mobile}
      <a href="baumontage.html">Baumontage</a>
      <a href="index.html#ueber-uns">Über uns</a>
      <a href="{BOOKING}" {EXT}>Online Termin buchen ↗</a>
      <a href="index.html#kontakt">Kontakt &amp; Öffnungszeiten</a>
      <a href="tel:{PHONE_TEL}">Anrufen: {PHONE_DISPLAY}</a>
    </nav>
  </header>

  <main id="inhalt" class="wrap">
"""

def footer():
    svc_link = '\n        <a href="services.html">Services &amp; Preise</a>' if SERVICES_LIVE else ""
    channel = (f'\n        <a class="social-wa" href="{WHATSAPP_CHANNEL}" {EXT} aria-label="WhatsApp-Kanal von MAMEI Elektronik" title="WhatsApp-Kanal">{I["whatsapp"]}</a>'
               if WHATSAPP_CHANNEL else "")
    return f"""  </main>

  <footer class="site-footer wrap">
    <div>
      <strong>MAMEI Elektronik GmbH · Telekom Partner Shop Gersfeld</strong>
      <address>Ursinusstr. 13, 36129 Gersfeld (Rhön) · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> · <a href="{WHATSAPP}" {EXT}>WhatsApp</a> · <a href="mailto:{MAIL}">{MAIL}</a></address>
    </div>
    <div class="footer-bottom">
      <nav class="footer-links" aria-label="Footer">
        <a class="footer-desktop" href="index.html#kontakt">Öffnungszeiten</a>
        <a class="footer-desktop" href="index.html#kontakt">Anfahrt</a>{svc_link}
        <a class="footer-desktop" href="baumontage.html">Baumontage</a>
        <a href="impressum.html">Impressum</a>
        <a href="datenschutz.html">Datenschutz</a>
      </nav>
      <div class="footer-social">{channel}
        <a class="social-fb" href="{FACEBOOK}" {EXT} aria-label="MAMEI Elektronik auf Facebook" title="Facebook">{I["facebook"]}</a>
        <a class="social-ig" href="{INSTAGRAM}" {EXT} aria-label="MAMEI Elektronik auf Instagram" title="Instagram">{I["instagram"]}</a>
      </div>
      <p class="footer-copy">© <span data-year>2026</span> · <a href="https://bballin.me/" target="_blank" rel="noopener noreferrer author" title="Website von Bettina Ballin">Bettina Ballin</a></p>
    </div>
  </footer>

  <div class="mobile-bar" aria-label="Schnellkontakt">
    <a class="button button-outline" href="tel:{PHONE_TEL}">{I["phone"]} Anrufen</a>
    <a class="button button-primary" href="{BOOKING}" {EXT}>{I["cal"]} Termin</a>
  </div>

  <a class="wa-float" href="{WHATSAPP}" {EXT} aria-label="Per WhatsApp schreiben: {WA_DISPLAY}" title="Per WhatsApp schreiben"><svg viewBox="0 0 1024 1024" aria-hidden="true" focusable="false"><rect width="1024" height="1024" rx="265" fill="#00DB40"/><path fill="#fff" d="M522 141C320.419 141 157 304.419 157 506C157 572.322 174.689 634.507 205.606 688.101L157 871L346.617 826.173C398.664 854.744 458.429 871 522 871C723.581 871 887 707.581 887 506C887 304.419 723.581 141 522 141ZM522 805.624C460.998 805.624 404.254 787.388 356.919 756.079L244.891 784.61L276.314 677.536C242.322 628.944 222.376 569.801 222.376 506C222.376 340.52 356.52 206.376 522 206.376C687.48 206.376 821.624 340.52 821.624 506C821.624 671.48 687.48 805.624 522 805.624Z"/><path fill="#fff" d="M607.527 554.187L695.836 595.825C699.892 597.737 702.488 601.847 702.123 606.315C701.163 617.934 696.506 641.226 675.626 662.099C616.692 721.033 510.876 654.36 506.577 651.778C480.554 637.799 455.815 619.09 432.374 595.642C408.933 572.201 390.217 547.462 376.238 521.439C373.656 517.14 306.983 411.317 365.917 352.39C386.796 331.51 410.082 326.853 421.701 325.893C426.169 325.528 430.279 328.124 432.192 332.18L473.829 420.489C475.802 424.667 474.937 429.635 471.666 432.899L440.627 463.938C433.915 470.65 431.942 481.1 436.565 489.393C447.887 509.705 463.115 529.259 480.764 547.252C498.757 564.894 518.318 580.129 538.623 591.451C546.917 596.075 557.366 594.108 564.078 587.389L595.117 556.35C598.381 553.086 603.35 552.221 607.527 554.187Z"/></svg></a>

  <script src="assets/js/main.js" defer></script>
</body>
</html>
"""

def form(kind, note):
    if kind == "termin":
        extra = """
          <label>Worum geht es?
            <select name="thema">
              <option>Mobilfunk &amp; Tarife</option><option>Internet, Telefonie &amp; TV</option><option>Hardware</option>
              <option>Seniorenprodukte</option><option>Smart Home</option><option>Baumontage</option><option>Etwas anderes</option>
            </select>
          </label>
          <label>Wunschtermin <span class="optional">(optional)</span>
            <input type="text" name="wunschtermin" placeholder="z. B. Freitag Nachmittag" autocomplete="off">
          </label>"""
    else:
        extra = """
          <label>Art der Montage
            <select name="thema">
              <option>Glasfaser / Hausanschluss im Gebäude</option><option>Netzwerk- &amp; Datenverkabelung</option>
              <option>WLAN-Ausleuchtung / Access Points</option><option>Sat- &amp; Antennentechnik</option>
              <option>Smart-Home-Vorbereitung</option><option>Noch unklar – bitte beraten</option>
            </select>
          </label>
          <label>Ort des Objekts <span class="optional">(optional)</span>
            <input type="text" name="wunschtermin" placeholder="z. B. Gersfeld, Neubau EFH" autocomplete="off">
          </label>"""
    form_id = ' id="kontaktformular"' if kind == "termin" else ""
    title = '\n          <p class="eyebrow">Kontaktformular</p>' if kind == "termin" else ""
    return f"""
        <form class="panel"{form_id} action="kontakt.php" method="post" data-validate novalidate>
          <input type="hidden" name="art" value="{kind}">
          <input type="hidden" name="ts" value="">
          <div class="hp" aria-hidden="true"><label>Firma <input type="text" name="firma" tabindex="-1" autocomplete="off"></label></div>{title}
          <p class="form-note">{note}</p>
          <div class="form-row">
            <label>Dein Name <span class="req" aria-hidden="true">*</span><input type="text" name="name" required autocomplete="name" maxlength="120"></label>
            <label>Telefonnummer <span class="req" aria-hidden="true">*</span><input type="tel" name="telefon" required autocomplete="tel" inputmode="tel" maxlength="40" placeholder="Für den Rückruf"></label>
          </div>
          <label>E-Mail <span class="optional">(optional)</span><input type="email" name="email" autocomplete="email" maxlength="160" placeholder="Falls du lieber eine schriftliche Bestätigung möchtest"></label>
          <div class="form-row">{extra}
          </div>
          <label>Deine Nachricht <span class="optional">(optional)</span>
            <textarea name="nachricht" maxlength="3000" placeholder="Kurz beschreiben, worum es geht – wir melden uns."></textarea>
          </label>
          <label class="check">
            <input type="checkbox" name="consent" value="1" required>
            <span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung meiner Anfrage verarbeitet werden. Hinweise dazu in der <a href="datenschutz.html">Datenschutzerklärung</a>.</span>
          </label>
          <p class="form-error" role="alert" aria-live="polite"></p>
          <button class="button button-primary" type="submit">Anfrage senden</button>
          <p class="form-note"><span class="req">*</span> Pflichtfeld. Wir melden uns in der Regel innerhalb eines Werktags. Kein Newsletter, keine Weitergabe.</p>
        </form>"""

LD = """  <script type="application/ld+json">
  {"@context":"https://schema.org","@type":"ElectronicsStore","@id":"https://mamei.de/#store","name":"MAMEI Elektronik GmbH","url":"https://mamei.de/",
   "image":"https://mamei.de/assets/img/team.jpg","logo":"https://mamei.de/assets/img/mamei-maennchen.png","telephone":"+49 6654 918600","email":"info@mamei.de","foundingDate":"1994",
   "description":"Telekom Partner Shop in Gersfeld (Rhön): Mobilfunk, Internet & TV, Seniorenprodukte und Baumontage. Persönliche Beratung seit 1994.",
   "address":{"@type":"PostalAddress","streetAddress":"Ursinusstr. 13","postalCode":"36129","addressLocality":"Gersfeld (Rhön)","addressRegion":"Hessen","addressCountry":"DE"},
   "openingHoursSpecification":[
     {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Friday"],"opens":"10:00","closes":"12:00"},
     {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Thursday","Friday"],"opens":"15:00","closes":"18:00"},
     {"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"13:00"}],
   "priceRange":"€€","areaServed":"Gersfeld, Rhön, Landkreis Fulda"}
  </script>
"""

HOURS_HTML = """
            <div class="hours">
              <div data-day="1">Montag</div><div>10:00 – 12:00 · 15:00 – 18:00 Uhr</div>
              <div data-day="2">Dienstag</div><div>15:00 – 18:00 Uhr</div>
              <div data-day="3">Mittwoch</div><div class="closed">geschlossen</div>
              <div data-day="4">Donnerstag</div><div>15:00 – 18:00 Uhr</div>
              <div data-day="5">Freitag</div><div>10:00 – 12:00 · 15:00 – 18:00 Uhr</div>
              <div data-day="6">Samstag</div><div>10:00 – 13:00 Uhr</div>
            </div>"""

# Bereich „Folge uns“ auf der Startseite: mit WhatsApp-Kanal, sobald WHATSAPP_CHANNEL gesetzt ist.
if WHATSAPP_CHANNEL:
    FOLLOW_TEXT = "Aktuelle Angebote und Aktionen bekommst du direkt aufs Handy – in unserem WhatsApp-Kanal. Oder folge uns auf Facebook und Instagram."
    FOLLOW_CHANNEL_BTN = f'\n            <a class="button button-primary social-wa" href="{WHATSAPP_CHANNEL}" {EXT}>{I["whatsapp"]} WhatsApp-Kanal abonnieren</a>'
else:
    FOLLOW_TEXT = "Aktuelle Angebote und Aktionen findest du auf unseren Seiten bei Facebook und Instagram."
    FOLLOW_CHANNEL_BTN = ""

INDEX = f"""      <section class="hero" aria-labelledby="hero-title">
        <div>
          <p class="eyebrow">Dein Telekom Partner Shop in Gersfeld</p>
          <h1 id="hero-title">Handys, Tarife und persönliche Beratung <span class="highlight">– direkt vor Ort.</span></h1>
          <p class="hero-copy">Wir nehmen uns Zeit für dich. Persönliche Beratung und zuverlässiger Service ohne Wartezeit - bei MAMEI Elektronik in Gersfeld.</p>
          <div class="hero-actions">
            <a class="button button-primary button-pulse" href="{BOOKING}" {EXT}>{I["cal"]} Jetzt online Termin buchen</a>
          </div>
        </div>
        <div class="hero-visual">
          <div class="hero-slides" data-slideshow aria-label="Eindrücke aus dem Laden">
            <img class="hero-image is-active" src="assets/img/hero-laden.jpg" width="1600" height="747" alt="Der Laden von MAMEI Elektronik in Gersfeld: Beratungstheke und Vitrinen mit Smartphones" fetchpriority="high">
            <img class="hero-image" src="assets/img/hero-zubehoer.jpg" width="1600" height="900" alt="Zubehörwand mit Hüllen und Schutzfolien bei MAMEI Elektronik" loading="lazy" decoding="async">
            <img class="hero-image" src="assets/img/hero-theke.jpg" width="1600" height="747" alt="Verkaufstheke mit Telekom-Angeboten und Geräten bei MAMEI Elektronik" loading="lazy" decoding="async">
          </div>
          <div class="hero-dots" role="tablist" aria-label="Bild wählen">
            <button type="button" class="is-active" role="tab" aria-selected="true" aria-label="Bild 1"></button>
            <button type="button" role="tab" aria-selected="false" aria-label="Bild 2"></button>
            <button type="button" role="tab" aria-selected="false" aria-label="Bild 3"></button>
          </div>
          <span class="hero-status" data-open-status><i class="status-dot" aria-hidden="true"></i><span data-open-text>Öffnungszeiten siehe unten</span></span>
        </div>
        <nav class="hero-services" aria-label="Unsere Services">
          <a href="#mobilfunk"><span class="hero-service-icon">{I["mobile"]}</span><span>Mobilfunk</span></a>
          <a href="#internet"><span class="hero-service-icon">{I["router"]}</span><span>Internet &amp;<br>Festnetz</span></a>
          <a href="baumontage.html"><span class="hero-service-icon">{I["helmet"]}</span><span>Baumontage</span></a>
          <a href="{SERVICES_HREF}"><span class="hero-service-icon">{I["care"]}</span><span>Weitere<br>Services</span></a>
        </nav>
      </section>

      <section class="section" id="termin" aria-labelledby="termin-title">
        <div class="split">
          <div class="panel panel-dark">
            <p class="eyebrow">Termin vereinbaren</p>
            <h2 id="termin-title">Online buchen</h2>
            <p>Wähle im Telekom-Buchungsportal einfach Tag und Uhrzeit. Für Beratungen zu Tarif, Internet oder TV.</p>
            <a class="button button-primary button-light-on-dark" href="{BOOKING}" {EXT}>{I["cal"]} Jetzt online Termin buchen ↗</a>
            <div class="contact-list">
              <a href="tel:{PHONE_TEL}">{I["phone"]}<span>{PHONE_DISPLAY}<small>Telefonisch zu den Öffnungszeiten</small></span></a>
              <a href="mailto:{MAIL}?subject=Terminanfrage">{I["mail"]}<span>{MAIL}<small>Wir antworten werktags</small></span></a>
              <a href="#kontakt">{I["pin"]}<span>Ursinusstr. 13, 36129 Gersfeld<small>Oder einfach vorbeikommen</small></span></a>
            </div>
          </div>
{form("termin", "Keinen passenden Slot gefunden oder ein anderes Anliegen? Schreibe uns deinen Terminwunsch oder dein Anliegen – wir rufen zurück.")}
        </div>
      </section>

      <section class="section" id="leistungen" aria-labelledby="leistungen-title">
        <div class="section-heading"><h2 id="leistungen-title">Womit wir dir helfen</h2></div>
        <div class="service-grid">
          <a class="service-card" href="#mobilfunk">
            <div class="service-icon" aria-hidden="true">{I["mobile"]}</div>
            <h2>Mobilfunk</h2><p>Tarife &amp; Smartphones</p><span class="text-link">Entdecken ↗</span>
          </a>
          <a class="service-card" href="#internet">
            <div class="service-icon" aria-hidden="true">{I["wifi"]}</div>
            <h2>Internet &amp; Telefonie</h2><p>DSL, Glasfaser &amp; TV</p><span class="text-link">Entdecken ↗</span>
          </a>
          <a class="service-card" href="#service">
            <div class="service-icon" aria-hidden="true">{I["tool"]}</div>
            <h2>Service</h2><p>Einrichtung &amp; Hilfe</p><span class="text-link">Service ansehen ↗</span>
          </a>
          <a class="service-card" href="#senioren">
            <div class="service-icon" aria-hidden="true">{I["keypad"]}</div>
            <h2>Seniorenprodukte</h2><p>Einfach &amp; gut erklärt</p><span class="text-link">Entdecken ↗</span>
          </a>
          <a class="service-card wide" href="baumontage.html">
            <div class="service-icon" aria-hidden="true">{I["helmet"]}</div>
            <div><h2>Baumontage <span class="tag">Neu</span></h2><p>Glasfaser, Netzwerk, WLAN und Smart Home gleich beim Bau mitdenken – wir montieren vor Ort.</p></div>
            <span class="text-link">Mehr erfahren ↗</span>
          </a>
          <a class="service-card wide" href="#termin">
            <div class="service-icon" aria-hidden="true">{I["cal"]}</div>
            <div><h2>Beratung</h2><p>Persönlich &amp; unkompliziert – mit Termin ohne Wartezeit.</p></div>
            <span class="text-link">Termin buchen ↗</span>
          </a>
        </div>
      </section>

      <section class="section"><div class="about-panel" aria-labelledby="about-title">
        <p class="eyebrow">Persönlich. Kompetent. Vor Ort.</p>
        <h2 id="about-title">Gute Technik beginnt mit guter Beratung.</h2>
        <p>Seit 1994 ein Familienbetrieb in der Rhön. Wir hören zu, rechnen ehrlich vor und finden gemeinsam die Lösung, die wirklich zu dir passt – auch wenn es der kleinere Tarif ist.</p>
        <a class="text-link" href="#ueber-uns">Lerne MAMEI kennen ↗</a>
      </div></section>

      <section class="section" aria-labelledby="details-title">
        <div class="section-heading">
          <h2 id="details-title">Das machen wir für dich</h2>
          <p>Alles aus einer Hand, alles vor Ort. Wenn du dir nicht sicher bist, was du brauchst: Einfach vorbeikommen, wir finden es gemeinsam heraus.</p>
        </div>
        <div class="detail-grid">
          <article class="detail-card" id="mobilfunk">
            <div class="service-icon" aria-hidden="true">{I["mobile"]}</div>
            <div>
              <h3>Mobilfunk &amp; Tarife</h3>
              <p>Als Telekom &amp; congstar Partner Shop beraten wir zu allen Tarifen von Telekom und congstar – für Privat- und Geschäftskunden.</p>
              <ul><li>Neuvertrag und Vertragsverlängerung</li><li>Rufnummernmitnahme von anderen Anbietern</li><li>Tarifcheck für bestehende Verträge</li><li>Smartphones, Zubehör und Einrichtung vor Ort</li><li>Lösungen für Betriebe in der Region</li></ul>
            </div>
          </article>
          <article class="detail-card" id="internet">
            <div class="service-icon" aria-hidden="true">{I["wifi"]}</div>
            <div>
              <h3>Internet, Telefonie &amp; TV</h3>
              <p>Wir prüfen, was an deiner Adresse verfügbar ist, kümmern uns um den Anschluss und richten Router und WLAN so ein, dass es im ganzen Haus funktioniert.</p>
              <ul><li>Verfügbarkeitscheck für DSL und Glasfaser</li><li>Anschluss, Anbieterwechsel und Umzug</li><li>Router-Einrichtung und WLAN-Optimierung</li><li>TV – auch ohne Internetanschluss</li><li>Hilfe, wenn es mal nicht läuft</li></ul>
            </div>
          </article>
          <article class="detail-card" id="service">
            <div class="service-icon" aria-hidden="true">{I["tool"]}</div>
            <div>
              <h3>Service &amp; Einrichtung</h3>
              <p>Neues Gerät, Datenumzug oder ein Handy, das nicht mehr will? Wir richten ein, helfen weiter und kümmern uns darum, wenn etwas repariert werden muss.</p>
              <ul><li>Einrichtung neuer Geräte direkt im Laden</li><li>Datenübertragung vom alten aufs neue Gerät</li><li>Zubehör, Hüllen und Schutzfolien</li><li>Hilfe, wenn mit Handy oder Tarif etwas nicht stimmt</li><li>Reparaturen über unsere Partnerwerkstatt – wir schicken dein Gerät für dich ein</li></ul>
            </div>
          </article>
          <article class="detail-card" id="senioren">
            <div class="service-icon" aria-hidden="true">{I["keypad"]}</div>
            <div>
              <h3>Seniorenprodukte</h3>
              <p>Technik, die einfach zu bedienen ist: große Tasten, klare Anzeige, Hilfe auf Knopfdruck. Wir nehmen uns Zeit und erklären alles in Ruhe.</p>
              <ul><li>Handys mit Notruffunktion</li><li>Großtastentelefone für zu Hause</li><li>Smartphone-Lernbücher</li><li>Einrichtung und Einweisung im Laden</li></ul>
            </div>
          </article>
        </div>
      </section>

      <section class="section" id="services" aria-labelledby="services-title">
        <div class="section-heading">
          <h2 id="services-title">Weitere Services</h2>
          <p>Die kleinen Dinge rund ums Handy, die wir im Laden für dich erledigen.</p>
        </div>
        <ul class="svc-list"><li><strong>Datenübertragung aufs neue Smartphone</strong><span>Kontakte, Fotos und Videos, WhatsApp und weitere Apps, Google- oder iOS-Konto, verfügbare Software-Updates</span></li><li><strong>Smartphone-Ersteinrichtung</strong><span>Google- oder iOS-Konto, auf Wunsch WhatsApp und andere Apps, verfügbare Software-Updates</span></li><li><strong>Einrichtung Großtastenhandy</strong><span>SIM-Karte einlegen, Datum und Uhrzeit einstellen, auf Wunsch bis zu 5 Kontakte einspeichern</span></li><li><strong>SIM-Karte stanzen</strong><span>Auf Micro- oder Nano-SIM</span></li><li><strong>Ersatzkarte bei Verlust</strong><span>Wenn SIM-Karte oder Handy verloren gegangen sind</span></li><li><strong>Ersatzkarte bei Defekt</strong><span>Wenn die SIM-Karte plötzlich nicht mehr funktioniert</span></li><li><strong>PIN-/PUK-Abfrage</strong><span>Wenn du PIN oder PUK vergessen hast</span></li><li><strong>Prepaidkarte schalten oder reaktivieren</strong><span>Neue Karte freischalten oder eine alte wieder in Betrieb nehmen</span></li><li><strong>Kostenvoranschlag für die Versicherung</strong><span>Für die Schadensmeldung bei deiner Versicherung</span></li><li><strong>Vor-Ort-Service</strong><span>Wir kommen zu dir nach Hause – abgerechnet nach Zeit</span></li></ul>
        <p class="price-note">Was ein Service kostet, sagen wir dir vorher. Für Bestandskunden – Smartphone, Handy oder Vertrag bei uns gekauft – sind Einrichtung, Datenübertragung und SIM-Stanzen günstiger.</p>
      </section>

      <section class="section" aria-labelledby="ablauf-title">
        <div class="section-heading"><h2 id="ablauf-title">So läuft ein Besuch bei MAMEI</h2></div>
        <div class="steps">
          <div class="step"><div class="step-num">1</div><h3>Vorbeikommen oder Termin machen</h3><p>Zu den Öffnungszeiten einfach in den Laden kommen. Wer sicher ohne Wartezeit beraten werden will, vereinbart kurz einen Termin.</p></div>
          <div class="step"><div class="step-num">2</div><h3>In Ruhe beraten lassen</h3><p>Wir hören zu, was du brauchst, und zeigen dir die Möglichkeiten – mit allen Kosten auf dem Tisch. Entscheiden darfst du.</p></div>
          <div class="step"><div class="step-num">3</div><h3>Eingerichtet mitnehmen</h3><p>Neues Handy oder neuer Router: Du gehst mit einem Gerät nach Hause, das funktioniert. Und wenn später etwas ist, bist du bei uns bekannt.</p></div>
        </div>
      </section>

      <section class="section" id="ueber-uns" aria-labelledby="ueber-title">
        <div class="about-grid">
          <img class="offer-image" src="assets/img/team.jpg" width="1400" height="933" alt="Das Team von MAMEI Elektronik in Gersfeld" loading="lazy">
          <div class="about-copy">
            <p class="eyebrow">Über uns</p>
            <h2 id="ueber-title">Über 30 Jahre, ein Laden, dieselben Gesichter.</h2>
            <p>MAMEI Elektronik gibt es seit 1994 in Gersfeld. Was als kleines Fachgeschäft begann, ist heute der Telekom Partner Shop für die Rhön – geführt von Vanessa und Markus Meiß, mit einem Team, das viele Kunden seit Jahren kennt.</p>
            <p>Wir glauben, dass Technik dann gut ist, wenn sie einfach funktioniert. Deshalb nehmen wir uns Zeit, erklären so lange, bis es passt, und sind auch nach dem Kauf noch da. Kein Callcenter – sondern Menschen, die man in Gersfeld auf der Straße trifft.</p>
            <div class="facts">
              <div class="fact"><strong>1994</strong><span>gegründet, Familienbetrieb</span></div>
              <div class="fact"><strong>Telekom</strong><span>Partner Shop vor Ort</span></div>
              <div class="fact"><strong>Rhön</strong><span>zuhause in Gersfeld</span></div>
            </div>
          </div>
        </div>
      </section>

      <section class="section" aria-labelledby="faq-title">
        <div class="section-heading"><h2 id="faq-title">Häufige Fragen</h2></div>
        <div class="faq">
          <details><summary>Brauche ich einen Termin?</summary><p>Nein. Zu den Öffnungszeiten kannst du jederzeit vorbeikommen. Für ausführliche Beratungen – zum Beispiel zum Internetanschluss oder zu einem neuen Tarif – empfehlen wir einen Termin, dann musst du nicht warten.</p></details>
          <details><summary>Kann ich meine Rufnummer mitnehmen?</summary><p>Ja. Bei einem Wechsel zur Telekom kümmern wir uns um die Rufnummernmitnahme. Bring am besten eine aktuelle Rechnung deines bisherigen Anbieters mit, dann geht es schneller.</p></details>
          <details><summary>Gibt es bei mir Glasfaser?</summary><p>Das prüfen wir im Laden in wenigen Minuten anhand deiner Adresse. Falls noch kein Glasfaser verfügbar ist, zeigen wir dir, was aktuell die beste Alternative ist.</p></details>
          <details><summary>Helft ihr auch bei der Einrichtung?</summary><p>Immer. Neues Handy, neuer Router oder Smart-Home-Gerät: Wir richten es mit dir zusammen ein und übertragen auf Wunsch deine Daten vom alten Gerät.</p></details>
          <details><summary>Beratet ihr auch Geschäftskunden?</summary><p>Ja. Für Betriebe, Praxen und Vereine in der Region finden wir passende Mobilfunk- und Internetlösungen – und einen Ansprechpartner, der später auch noch da ist.</p></details>
          <details><summary>Repariert ihr auch Handys?</summary><p>Wir reparieren nicht selbst im Laden, sondern arbeiten mit einer Partnerwerkstatt zusammen. Du kannst dein Gerät bei uns abgeben, wir schicken es für dich ein. Wie lange das dauert und was es kostet, hängt vom Gerät und vom Schaden ab – frag am besten kurz bei uns nach.</p></details>
        </div>
      </section>

      <section class="section" id="kontakt" aria-labelledby="kontakt-title">
        <div class="section-heading"><h2 id="kontakt-title">Kontakt &amp; Öffnungszeiten</h2><p>Mitten in Gersfeld – wir freuen uns auf dich.</p></div>
        <div class="contact-grid">
          <div class="contact-card">
            <h3>{I["pin"]} Adresse</h3>
            <address><strong>MAMEI Elektronik GmbH</strong><br>Ursinusstr. 13<br>36129 Gersfeld (Rhön)</address>
            <p><a href="https://www.google.com/maps/dir/?api=1&amp;destination=Ursinusstr.%2013%2C%2036129%20Gersfeld" target="_blank" rel="noopener noreferrer">Route planen (Google Maps) ↗</a></p>
          </div>
          <div class="contact-card">
            <h3>{I["clock"]} Öffnungszeiten</h3>{HOURS_HTML}
          </div>
          <div class="contact-card">
            <h3>{I["phone"]} Erreichbarkeit</h3>
            <p>Telefon: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br>WhatsApp: <a href="{WHATSAPP}" {EXT}>{WA_DISPLAY}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
            <p>Außerhalb der Öffnungszeiten: Schreibe uns eine <a href="{WHATSAPP}" {EXT}>WhatsApp</a> oder nutze das <a href="#kontaktformular">Kontaktformular</a> – wir melden uns am nächsten Werktag.</p>
          </div>
        </div>
      </section>

      <section class="section" aria-labelledby="follow-title">
        <div class="follow-panel">
          <div class="follow-copy">
            <p class="eyebrow">Immer auf dem Laufenden</p>
            <h2 id="follow-title">Keine Aktion mehr verpassen.</h2>
            <p>{FOLLOW_TEXT}</p>
          </div>
          <div class="follow-actions">{FOLLOW_CHANNEL_BTN}
            <a class="button button-outline social-fb" href="{FACEBOOK}" {EXT}>{I["facebook"]} Facebook</a>
            <a class="button button-outline social-ig" href="{INSTAGRAM}" {EXT}>{I["instagram"]} Instagram</a>
          </div>
        </div>
      </section>
"""

BAU = f"""      <section class="hero hero-sub"><div>
        <nav class="breadcrumb" aria-label="Brotkrumen"><a href="index.html">Start</a><span>›</span><span>Baumontage</span></nav>
        <p class="eyebrow">Baumontage · Neu bei MAMEI</p>
        <h1>Technik, die beim Bau schon mitgedacht ist.</h1>
        <p class="hero-copy">Glasfaser, Netzwerk, WLAN, Sat und Smart Home: Wer das in der Bauphase plant, spart später Kabelkanäle, Ärger und Geld. Wir montieren vor Ort in Gersfeld und Umgebung – sauber, abgestimmt mit Bauherren und Elektrikern.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="#anfrage">{I["cal"]} Montage anfragen</a>
          <a class="button button-outline" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a>
        </div>
      </div></section>

      <section class="section" aria-labelledby="bau-leistungen">
        <div class="section-heading"><h2 id="bau-leistungen">Das montieren wir</h2></div>
        <div class="detail-grid">
          <article class="detail-card"><div class="service-icon" aria-hidden="true">{I["wifi"]}</div><div><h3>Glasfaser im Gebäude</h3><p>Vom Hausübergabepunkt bis zum Router: Wir verlegen und schließen an, damit der Glasfaseranschluss dort ankommt, wo er gebraucht wird.</p><ul><li>Inhouse-Verkabelung ab Hausanschluss</li><li>Glasfaser-Dose im Wohnbereich</li><li>Abstimmung mit dem Netzbetreiber</li></ul></div></article>
          <article class="detail-card"><div class="service-icon" aria-hidden="true">{I["hammer"]}</div><div><h3>Netzwerk- &amp; Datenverkabelung</h3><p>LAN-Dosen in jedem Raum, ein sauberer Netzwerkschrank und WLAN-Zugangspunkte dort, wo sie wirklich etwas bringen.</p><ul><li>Netzwerkdosen und Patchfeld</li><li>WLAN-Ausleuchtung mit Access Points</li><li>Vorbereitung für Homeoffice und Streaming</li></ul></div></article>
          <article class="detail-card"><div class="service-icon" aria-hidden="true">{I["tool"]}</div><div><h3>Sat- &amp; Antennentechnik</h3><p>Fernsehempfang per Satellit oder Antenne – ausgerichtet, verteilt und angeschlossen. Auch bei Mehrfamilienhäusern.</p><ul><li>Satellitenanlagen und Multischalter</li><li>Antennendosen in den Wohnräumen</li><li>Kombination mit TV über Internet</li></ul></div></article>
          <article class="detail-card"><div class="service-icon" aria-hidden="true">{I["home"]}</div><div><h3>Smart-Home-Vorbereitung</h3><p>Rollläden, Licht, Heizung, Türkommunikation: Wir planen mit, welche Leitungen und Komponenten es braucht – ohne Nachrüstärger.</p><ul><li>Beratung in der Planungsphase</li><li>Montage und Einrichtung der Komponenten</li><li>Einweisung zur Übergabe</li></ul></div></article>
        </div>
      </section>

      <section class="section"><div class="about-panel" aria-labelledby="bau-wen">
        <p class="eyebrow">Für wen</p>
        <h2 id="bau-wen">Bauherren, Handwerk, Gewerbe.</h2>
        <p>Private Bauherren bei Neubau oder Sanierung. Elektriker und Bauträger, die Daten-, Glasfaser- und Sat-Technik ergänzen wollen. Praxen, Büros, Ferienwohnungen und Mehrfamilienhäuser, bei denen Netzwerk und Empfang einfach laufen müssen – und später von uns betreut werden.</p>
        <a class="text-link" href="#anfrage">Projekt anfragen ↗</a>
      </div></section>

      <section class="section" aria-labelledby="bau-ablauf">
        <div class="section-heading"><h2 id="bau-ablauf">In drei Schritten</h2></div>
        <div class="steps">
          <div class="step"><div class="step-num">1</div><h3>Anfrage</h3><p>Kurz beschreiben, was gebaut wird und was du dir vorstellst. Pläne oder Fotos helfen, sind aber kein Muss.</p></div>
          <div class="step"><div class="step-num">2</div><h3>Termin vor Ort &amp; Angebot</h3><p>Wir schauen uns das Objekt an, besprechen Wünsche und Möglichkeiten und machen ein Angebot mit klaren Positionen – bevor wir anfangen.</p></div>
          <div class="step"><div class="step-num">3</div><h3>Montage &amp; Übergabe</h3><p>Sauber montiert, geprüft, eingerichtet und erklärt. Und wenn später eine Frage auftaucht: Der Laden ist um die Ecke.</p></div>
        </div>
      </section>

      <section class="section" id="anfrage" aria-labelledby="bau-anfrage">
        <div class="split">
          <div class="panel panel-dark">
            <p class="eyebrow">Anfrage</p>
            <h2 id="bau-anfrage">Erzähl uns von deinem Projekt.</h2>
            <p>Drei Felder, keine Registrierung. Wir melden uns innerhalb eines Werktags und vereinbaren bei Bedarf einen Vor-Ort-Termin.</p>
            <div class="contact-list">
              <a href="tel:{PHONE_TEL}">{I["phone"]}<span>{PHONE_DISPLAY}<small>Direkt anrufen</small></span></a>
              <a href="mailto:{MAIL}?subject=Anfrage%20Baumontage">{I["mail"]}<span>{MAIL}<small>Pläne oder Fotos gern als Anhang</small></span></a>
            </div>
          </div>
{form("baumontage", "Anfrage für Baumontage – wir rufen zurück und schlagen einen Vor-Ort-Termin vor.")}
        </div>
      </section>

      <section class="section" aria-labelledby="bau-faq">
        <div class="section-heading"><h2 id="bau-faq">Gut zu wissen</h2></div>
        <div class="faq">
          <details><summary>Wann sollte ich mich melden?</summary><p>Am besten, bevor der Elektriker mit der Rohinstallation beginnt. Dann können Leerrohre und Dosen gleich eingeplant werden. Aber auch im Bestand finden wir fast immer einen Weg.</p></details>
          <details><summary>Arbeitet ihr mit meinem Elektriker zusammen?</summary><p>Ja, gern. Wir stimmen uns ab, wer was macht, damit es keine doppelten Wege gibt. Viele Betriebe in der Region kennen uns schon.</p></details>
          <details><summary>Was kostet eine Montage?</summary><p>Das hängt vom Umfang ab. Nach dem Vor-Ort-Termin bekommst du ein Angebot mit allen Positionen – ohne versteckte Kosten. Erst wenn du zustimmst, legen wir los.</p></details>
          <details><summary>In welchem Umkreis seid ihr unterwegs?</summary><p>Rund um Gersfeld und in der Rhön. Wenn dein Objekt weiter weg liegt, frag einfach kurz an – oft geht mehr als man denkt.</p></details>
        </div>
      </section>
"""

# Preise von der bisherigen Services-Seite (mamei.de/services) – laut Vanessa NICHT aktuell (Vorgaben aus dem
# Brodos-Shop). Durch die neue Preisliste ersetzen, dann oben SERVICES_LIVE = True setzen. Achtung: Reparaturen
# laufen über die Partnerwerkstatt, nicht im Laden – die Gruppe „Reparatur“ entsprechend anpassen oder streichen.
# "ab"-Preise inkl. MwSt., None = kostenlos.
PRICES = [
 ("mobile", "Smartphone einrichten", "Neues Gerät? Wir richten es mit dir ein und ziehen deine Daten um.", [
   ("Ersteinrichtung", "ab 29,90 €"),
   ("Google-Dienste installieren", "ab 29,90 €"),
   ("Datenübertragung vom alten Handy", "ab 49,90 €"),
   ("Apps installieren", None),
   ("Displayfolie anbringen", None),
 ]),
 ("repair", "Reparatur", "Wir schauen uns das Gerät an und sagen dir vorher, was es kostet.", [
   ("Fehlerdiagnose", None),
   ("Kostenvoranschlag", "ab 22,00 €"),
   ("Smartphone-Reparatur", "ab 22,00 €"),
 ]),
 ("cal", "Verträge, Tarife & SIM", "Papierkram, SIM-Karten und Tarifwechsel – wir erledigen das mit dir.", [
   ("Tarifberatung Mobilfunk", "ab 0,99 €"),
   ("Tarifberatung Festnetz", "ab 0,99 €"),
   ("Vertragsabwicklung", "ab 14,95 €"),
   ("SIM-Karten-Service", "ab 17,95 €"),
   ("Prepaid-Karte registrieren", "ab 17,95 €"),
   ("Prepaid-Karte aufladen", None),
   ("Leihhandy", "ab 10,00 €"),
 ]),
 ("home", "Bei dir vor Ort", "Wir kommen vorbei und richten Technik direkt bei dir zu Hause ein.", [
   ("DSL-Router installieren", "ab 47,50 €"),
   ("Computer installieren", "ab 47,50 €"),
   ("Smart Home installieren", "ab 30,00 €"),
   ("Smart Home konfigurieren", "ab 30,00 €"),
 ]),
]

def price_card(icon, title, intro, rows):
    items = "".join(
        f'<li><span>{name}</span><span class="price{" price-free" if price is None else ""}">{price or "kostenlos"}</span></li>'
        for name, price in rows)
    return (f'          <article class="price-card"><div class="price-head"><div class="service-icon" aria-hidden="true">{I[icon]}</div>'
            f'<div><h2>{title}</h2><p>{intro}</p></div></div><ul class="price-list">{items}</ul></article>')

SERVICES = f"""      <section class="hero hero-sub"><div>
        <nav class="breadcrumb" aria-label="Brotkrumen"><a href="index.html">Start</a><span>›</span><span>Services &amp; Preise</span></nav>
        <p class="eyebrow">Services &amp; Preise</p>
        <h1>Hilfe rund ums Smartphone – mit Preis vorab.</h1>
        <p class="hero-copy">Einrichten, reparieren, Verträge, SIM-Karten oder Technik bei dir zu Hause: Hier siehst du, was unsere Services kosten. Vieles ist kostenlos, und bei allem anderen weißt du vorher, woran du bist.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="{BOOKING}" {EXT}>{I["cal"]} Termin buchen</a>
          <a class="button button-outline" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a>
        </div>
      </div></section>

      <section class="section" aria-label="Preisliste">
        <div class="price-grid">
""" + "\n".join(price_card(*g) for g in PRICES) + f"""
        </div>
        <p class="price-note">Alle Preise inkl. MwSt. Bei „ab“-Preisen hängt der Endpreis von Gerät und Aufwand ab – wir nennen ihn dir, bevor wir loslegen. Reparaturen beginnen immer mit einem Kostenvoranschlag.</p>
      </section>

      <section class="section"><div class="about-panel" aria-labelledby="svc-cta">
        <p class="eyebrow">Nicht dabei, was du suchst?</p>
        <h2 id="svc-cta">Frag einfach – meistens finden wir eine Lösung.</h2>
        <p>Komm zu den Öffnungszeiten vorbei, ruf an unter {PHONE_DISPLAY} oder schreib uns per WhatsApp. Für ausführliche Beratungen buchst du am besten einen Termin.</p>
        <a class="text-link" href="{BOOKING}" {EXT}>Termin buchen ↗</a>
      </div></section>
"""

IMPRESSUM = f"""      <section class="hero hero-sub"><div>
        <nav class="breadcrumb" aria-label="Brotkrumen"><a href="index.html">Start</a><span>›</span><span>Impressum</span></nav>
        <h1>Impressum</h1>
      </div></section>
      <section class="section prose">
        <h2>Angaben gemäß § 5 DDG</h2>
        <p><strong>MAMEI Elektronik GmbH</strong><br>Ursinusstr. 13<br>36129 Gersfeld (Rhön)</p>
        <p>Vertreten durch die Geschäftsführung: Vanessa Meiß, Markus Meiß</p>
        <h3>Kontakt</h3>
        <p>Telefon: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
        <h3>Registereintrag</h3>
        <p>Eintragung im Handelsregister.<br>Registergericht: Amtsgericht Fulda<br>Registernummer: HRB 7581</p>
        <h3>Umsatzsteuer-ID</h3>
        <p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: DE 165600415</p>
        <h3>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h3>
        <p>Vanessa Meiß, Ursinusstr. 13, 36129 Gersfeld (Rhön)</p>
        <h2>Hinweis zur Streitbeilegung</h2>
        <p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen (§ 36 VSBG).</p>
        <h2>Haftung für Inhalte</h2>
        <p>Die Inhalte dieser Website wurden mit größter Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte können wir jedoch keine Gewähr übernehmen. Als Diensteanbieter sind wir für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt.</p>
        <h2>Haftung für Links</h2>
        <p>Unsere Website enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für diese fremden Inhalte übernehmen wir keine Gewähr; verantwortlich ist stets der jeweilige Anbieter oder Betreiber. Bei Bekanntwerden von Rechtsverletzungen werden wir derartige Links umgehend entfernen.</p>
        <h2>Bildnachweise</h2>
        <p>WhatsApp-Icon: <a href="https://www.flaticon.com/free-icons/whatsapp" title="whatsapp icons" target="_blank" rel="noopener noreferrer">Whatsapp icons created by Xinh Studio – Flaticon</a>. Übrige Fotos und Grafiken: MAMEI Elektronik GmbH.</p>
        <h2>Urheberrecht</h2>
        <p>Die durch uns erstellten Inhalte und Werke auf dieser Website unterliegen dem deutschen Urheberrecht. Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechts bedürfen der schriftlichen Zustimmung. „Telekom“ und das Telekom-Logo sind Marken der Deutsche Telekom AG; ihre Verwendung erfolgt im Rahmen der Partnerschaft.</p>
      </section>
"""

# Datenschutz, Abschnitt 6: Den WhatsApp-Kanal nur nennen, wenn er auch verlinkt ist.
SOCIAL_PRIVACY = "unsere Profile bei Facebook und Instagram (Anbieter: Meta Platforms Ireland Limited)"
if WHATSAPP_CHANNEL:
    SOCIAL_PRIVACY += " sowie auf unseren WhatsApp-Kanal (Anbieter: WhatsApp Ireland Limited)"

DATENSCHUTZ = f"""      <section class="hero hero-sub"><div>
        <nav class="breadcrumb" aria-label="Brotkrumen"><a href="index.html">Start</a><span>›</span><span>Datenschutzerklärung</span></nav>
        <h1>Datenschutzerklärung</h1>
        <p class="hero-copy">Kurz gesagt: Diese Website kommt ohne Tracking, ohne Cookies und ohne externe Dienste aus. Was wir verarbeiten, steht hier.</p>
      </div></section>
      <section class="section prose">
        <h2>1. Verantwortliche Stelle</h2>
        <p>MAMEI Elektronik GmbH, Ursinusstr. 13, 36129 Gersfeld (Rhön)<br>Telefon: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>, E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Vertreten durch die Geschäftsführung: Vanessa Meiß, Markus Meiß</p>
        <h2>2. Hosting</h2>
        <p>Diese Website wird bei der ALL-INKL.COM – Neue Medien Münnich, Hauptstraße 68, 02742 Friedersdorf, Deutschland, gehostet. Die Server stehen in Deutschland. Mit dem Anbieter besteht ein Vertrag zur Auftragsverarbeitung gemäß Art. 28 DSGVO.</p>
        <h3>Server-Logfiles</h3>
        <p>Beim Aufruf der Website erhebt der Hoster automatisch Informationen in sogenannten Server-Logfiles: IP-Adresse (gekürzt bzw. nach kurzer Zeit gelöscht), Datum und Uhrzeit, aufgerufene Seite, übertragene Datenmenge, Browsertyp und -version, Betriebssystem, Referrer-URL. Die Verarbeitung erfolgt auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO. Unser berechtigtes Interesse liegt in der technisch fehlerfreien Darstellung, der Sicherheit und der Stabilität der Website. Die Logfiles werden nach spätestens sieben Tagen gelöscht, sofern sie nicht zur Aufklärung eines Sicherheitsvorfalls benötigt werden.</p>
        <h2>3. Kontaktaufnahme</h2>
        <h3>Kontaktformular und Baumontage-Anfrage</h3>
        <p>Wenn du uns über das Kontaktformular oder die Baumontage-Anfrage kontaktierst, verarbeiten wir die von dir eingegebenen Angaben (Name, Telefonnummer, optional E-Mail-Adresse, Thema, Nachricht sowie Zeitpunkt der Anfrage) ausschließlich zur Bearbeitung deiner Anfrage. Die Angaben werden per E-Mail an unser Postfach übermittelt und dort gespeichert. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Anbahnung eines Vertrags) bzw. Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen). Die Daten werden gelöscht, sobald die Anfrage abschließend bearbeitet ist und keine gesetzlichen Aufbewahrungspflichten entgegenstehen, spätestens jedoch nach zwölf Monaten.</p>
        <p>Zum Schutz vor automatisierten Anfragen prüfen die Formulare ein verstecktes Feld und die Ausfüllzeit. Dabei werden keine externen Dienste eingesetzt und keine Daten an Dritte übermittelt.</p>
        <h3>E-Mail und Telefon</h3>
        <p>Wenn du uns per E-Mail oder Telefon kontaktierst, verarbeiten wir deine Angaben zur Bearbeitung des Anliegens (Art. 6 Abs. 1 lit. b und f DSGVO). Unsere E-Mail-Postfächer werden ebenfalls bei ALL-INKL.COM in Deutschland betrieben.</p>
        <h2>4. Cookies und Tracking</h2>
        <p>Diese Website setzt keine Cookies, speichert nichts im Browser und verwendet keine Analyse-, Tracking- oder Werbedienste. Es werden keine Daten an Google, Meta oder andere Drittanbieter übermittelt.</p>
        <h2>5. Schriftarten und Grafiken</h2>
        <p>Die verwendete Schriftart (Inter, SIL Open Font License) sowie alle Bilder und Icons werden von unserem eigenen Server ausgeliefert. Es werden keine Schriften von Google Fonts oder anderen externen Servern nachgeladen.</p>
        <h2>5a. Kontakt per WhatsApp</h2>
        <p>Du kannst uns auch per WhatsApp erreichen. Der Link auf unserer Website öffnet WhatsApp erst nach deinem Klick; bis dahin werden keine Daten an WhatsApp übertragen. Wenn du uns über WhatsApp schreibst, verarbeiten wir deine Nachricht und deine Telefonnummer zur Bearbeitung deines Anliegens (Art. 6 Abs. 1 lit. b und f DSGVO). Anbieter des Dienstes ist die WhatsApp Ireland Limited, 4 Grand Canal Square, Dublin 2, Irland; es gelten deren <a href="https://www.whatsapp.com/legal/privacy-policy-eea" target="_blank" rel="noopener noreferrer">Datenschutzhinweise</a>. Wir nutzen WhatsApp ausschließlich zur Kommunikation mit Kunden, die uns dort anschreiben, und löschen Chatverläufe, sobald das Anliegen erledigt ist. Wer das nicht möchte, erreicht uns genauso per Telefon, E-Mail oder Formular.</p>
        <h2>6. Externe Links und Online-Terminbuchung</h2>
        <p>Die Online-Terminbuchung erfolgt über ein externes Buchungsportal, das wir verlinken. Erst mit dem Klick auf den Link verlässt du unsere Website; Anbieter des Buchungsportals ist die Telekom Deutschland GmbH, Landgrabenweg 151, 53227 Bonn; für die Verarbeitung deiner Daten dort gelten die <a href="https://www.telekom.de/ueber-das-unternehmen/datenschutz" target="_blank" rel="noopener noreferrer">Datenschutzhinweise der Telekom</a>. Für die Routenplanung verlinken wir auf Google Maps (Anbieter: Google Ireland Limited). Der Link öffnet erst nach deinem Klick eine externe Website; vorher werden keine Daten an den Anbieter übertragen. Für die Inhalte verlinkter Seiten gelten die Datenschutzhinweise des jeweiligen Anbieters.</p>
        <p>Außerdem verlinken wir auf {SOCIAL_PRIVACY}. Das sind einfache Links ohne eingebundene Inhalte oder Plugins: Beim Besuch unserer Website werden keine Daten an diese Dienste übertragen. Erst wenn du einen der Links anklickst, verlässt du unsere Website, und es gelten die Datenschutzhinweise des jeweiligen Anbieters.</p>
        <h2>7. Deine Rechte</h2>
        <p>Du hast gegenüber uns folgende Rechte hinsichtlich der dich betreffenden personenbezogenen Daten:</p>
        <ul>
          <li>Recht auf Auskunft (Art. 15 DSGVO)</li><li>Recht auf Berichtigung (Art. 16 DSGVO)</li><li>Recht auf Löschung (Art. 17 DSGVO)</li>
          <li>Recht auf Einschränkung der Verarbeitung (Art. 18 DSGVO)</li><li>Recht auf Datenübertragbarkeit (Art. 20 DSGVO)</li>
          <li>Recht auf Widerspruch gegen Verarbeitungen auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO (Art. 21 DSGVO)</li>
        </ul>
        <p>Zur Ausübung deiner Rechte genügt eine formlose Nachricht an <a href="mailto:{MAIL}">{MAIL}</a>. Du hast außerdem das Recht, dich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Zuständig für uns ist der Hessische Beauftragte für Datenschutz und Informationsfreiheit, Gustav-Stresemann-Ring 1, 65189 Wiesbaden.</p>
        <h2>8. Datensicherheit</h2>
        <p>Diese Website nutzt eine TLS-Verschlüsselung (erkennbar am „https“ in der Adresszeile). Dadurch sind Daten, die du an uns übermittelst, auf dem Übertragungsweg vor dem Zugriff Dritter geschützt.</p>
        <h2>9. Änderungen</h2>
        <p>Wir passen diese Datenschutzerklärung an, wenn sich die Website oder die Rechtslage ändert. Es gilt die jeweils hier veröffentlichte Fassung.</p>
        <p><em>Stand: Dezember 2026</em></p>
      </section>
"""

DANKE = f"""      <section class="hero hero-sub"><div>
        <p class="eyebrow">Danke</p>
        <h1>Deine Anfrage ist angekommen.</h1>
        <p class="hero-copy">Wir melden uns in der Regel innerhalb eines Werktags per Telefon oder E-Mail. Wenn es eilig ist: <a href="tel:{PHONE_TEL}" style="color:var(--accent)">{PHONE_DISPLAY}</a> zu den Öffnungszeiten.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="index.html">Zurück zur Startseite</a>
          <a class="button button-outline" href="index.html#kontakt">Öffnungszeiten ansehen</a>
        </div>
      </div></section>
"""

NOTFOUND = f"""      <section class="hero hero-sub"><div>
        <p class="eyebrow">Fehler 404</p>
        <h1>Diese Seite gibt es nicht (mehr).</h1>
        <p class="hero-copy">Vielleicht ist der Link veraltet. Alles Wichtige findest du auf der Startseite – oder du rufst uns einfach an.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="/">Zur Startseite</a>
          <a class="button button-outline" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a>
        </div>
      </div></section>
"""

def page(fname, title, desc, body, current="", extra="", noindex=False):
    html = head(title, desc, fname, extra, noindex) + header(current) + body + footer()
    if fname == "404.html":
        for a in ("assets/", "index.html", "services.html", "baumontage.html", "impressum.html", "datenschutz.html"):
            html = html.replace(f'href="{a}', f'href="/{a}').replace(f'src="{a}', f'src="/{a}')
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname, len(html))

page("index.html", "MAMEI Elektronik – Handys, Tarife & Beratung | Telekom Partner Shop Gersfeld",
     "Mobilfunk, Internet & TV, Seniorenprodukte und Baumontage in Gersfeld (Rhön). Persönliche Beratung seit 1994 – Telekom Partner Shop.",
     INDEX, extra=LD)
page("baumontage.html", "Baumontage in der Rhön – Glasfaser, Netzwerk, Sat & Smart Home | MAMEI Elektronik",
     "Baumontage von MAMEI Elektronik Gersfeld: Glasfaser im Gebäude, Netzwerkverkabelung, WLAN, Sat-Technik und Smart-Home-Vorbereitung für Neubau und Sanierung.",
     BAU, current="baumontage")
if SERVICES_LIVE:
    page("services.html", "Services & Preise – Einrichtung, Reparatur, SIM & mehr | MAMEI Elektronik Gersfeld",
         "Smartphone einrichten, Reparatur, Vertrags- und SIM-Service, Router- und Smart-Home-Installation: alle Services von MAMEI Elektronik in Gersfeld mit Preisen.",
         SERVICES, current="services")
page("impressum.html", "Impressum | MAMEI Elektronik GmbH", "Impressum der MAMEI Elektronik GmbH, Gersfeld (Rhön).", IMPRESSUM, noindex=True)
page("datenschutz.html", "Datenschutzerklärung | MAMEI Elektronik GmbH", "Datenschutzerklärung der MAMEI Elektronik GmbH: Hosting, Kontaktformulare, Cookies, Rechte der Betroffenen.", DATENSCHUTZ, noindex=True)
page("danke.html", "Danke für deine Anfrage | MAMEI Elektronik", "Deine Anfrage ist bei MAMEI Elektronik angekommen.", DANKE, noindex=True)
page("404.html", "Seite nicht gefunden | MAMEI Elektronik", "Diese Seite existiert nicht.", NOTFOUND, noindex=True)
