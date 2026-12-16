# mamei.de – neue Website

Statische Website für MAMEI Elektronik GmbH, Gersfeld. Kein CMS, keine Datenbank, keine externen Dienste.
Aufbau: randlose Abschnitte mit feinen Linien statt Karten, Schieferblau, Plus Jakarta Sans. Auch der Einstieg der Startseite ist flächig gefüllt (`.hero-card` ist nur noch das Raster). Ausnahme: am Desktop stehen die vollflächig blauen Flächen (`.band-dark`, `.panel-dark`) als leicht gerundete Kästen in der Seitenspalte.

## Struktur

```
index.html          Startseite (Hero, Leistungen mit Fotos, Haltung + Ablauf, Weitere Services, Termin & Kontaktformular, Über uns, FAQ, Kontakt + Folge uns)
services.html       Services & Preise – derzeit ausgeblendet, wird nur mit `SERVICES_LIVE = True` gebaut (siehe unten)
baumontage.html     Unterseite Baumontage mit Anfrageformular
impressum.html      Impressum
datenschutz.html    Datenschutzerklärung
danke.html          Bestätigung nach Formularversand
404.html            Fehlerseite
kontakt.php         Formularhandler (sendet Anfragen per E-Mail)
.htaccess           HTTPS-Zwang, Weiterleitungen alter Shop-URLs, Sicherheits-Header, Caching
robots.txt, sitemap.xml
assets/css/style.css    Stylesheet
assets/js/main.js       Menü, Einblendungen, Sprungziele, Öffnungsstatus, Formularprüfung
assets/fonts/           Plus Jakarta Sans (variable WOFF2, lokal, OFL-Lizenz)
assets/img/             Bilder, Favicons, OG-Bild
```

## Deployment auf All-Inkl

Hochgeladen wird nur, was der Server braucht: `python3 build.py`, dann den Ordner `upload/` bzw. `mamei-upload.zip`
neu erzeugen (HTML-Seiten, `kontakt.php`, `robots.txt`, `sitemap.xml`, `.htaccess`, `assets/`). Nicht hochladen:
`build.py`, `README.md`, `Unser Service.docx`, `.git`, die `email`-Ordner.

**Achtung beim Domain-Umzug von Brodos:** Mit dem Umzug löscht Brodos alle Postfächer der Domain endgültig.
Vorher alle E-Mails sichern, die Postfächer bei All-Inkl neu anlegen und erst dann den Auth-Code bei All-Inkl eingeben.

1. Im KAS unter „Domain“ für mamei.de den Pfad auf das Verzeichnis setzen, in das diese Dateien hochgeladen werden.
2. Den Inhalt von `upload/` per SFTP hochladen, **inklusive `.htaccess`** (versteckte Datei).
3. Let's-Encrypt-Zertifikat im KAS aktivieren. Danach in `.htaccess` die HSTS-Zeile einkommentieren.
4. Postfach anlegen oder prüfen: `kontakt.php` sendet von `website@mamei.de`. Entweder dieses Postfach anlegen
   (kann eine reine Weiterleitung sein) oder `$ABSENDER` in `kontakt.php` auf `info@mamei.de` ändern.
   Im KAS unter „E-Mail“ den SPF-Eintrag der Domain prüfen, damit Formular-Mails nicht im Spam landen.
5. Formulare testen: Kontaktformular (Startseite) und Baumontage-Anfrage einmal absenden, Mail muss bei info@ ankommen.
6. Das Log `kontakt.log` (nur Zeitstempel und Status, keine Inhalte) wird per .htaccess vor Zugriff geschützt.
   Wer kein Log will: in `kontakt.php` `$LOG_DATEI = '';` setzen.

## Aufbau der Startseite: ein Abschnitt = ein Bildschirm

Am Desktop (Fenster ab 1041 px Breite und 710 px Höhe) ist jeder Abschnitt der Startseite genau einen Bildschirm hoch –
dafür sorgt die Klasse `screen` in `build.py` bzw. `.screen` im Stylesheet. Kontakt, „Folge uns“ und die Fußzeile bilden
zusammen den letzten Bildschirm (`.screen-end`). Auf Tablet und Handy sind die Abschnitte so hoch wie ihr Inhalt.

- Die Höhe von Kopf- und Fußzeile steht als `--hh` und `--fh` oben in `assets/css/style.css`. Wer dort etwas ändert
  (z. B. eine zusätzliche Zeile in der Fußzeile), passt die Werte an – sonst stimmt der letzte Bildschirm nicht mehr.
- Ab 1100 px Abschnittshöhe (sehr große Monitore) wachsen die Abschnitte nicht weiter mit.
- Kommt in einem Abschnitt viel Inhalt dazu, wird er einfach höher als der Bildschirm – es bricht nichts.
- Liegt ein Sprungziel mitten in einem Abschnitt (z. B. `#internet`), fährt `main.js` am Desktop den ganzen Abschnitt an.
- „Weitere Services“: Einträge stehen in `build.py` unter `MORE_SERVICES`; die zweispaltige Aufteilung ergibt sich daraus.

## Farben

Akzentfarbe ist Schieferblau (`--accent: #4b5a8d`, `--accent-dark: #2f3a5f`, `--accent-deep: #1f2742`). Alle Farben stehen als Variablen oben in `assets/css/style.css`.
Die Hero-Überschrift stammt aus dem Mockup; die Seite duzt weiterhin (das Mockup siezt) – falls gewünscht, in `build.py` umstellen.

## Termin-Button

Die „Termin buchen“-Buttons führen ins Telekom-Buchungsportal (`BOOKING_PORTAL` in `build.py`). Im Abschnitt `#termin`
stehen daneben Telefon, E-Mail, Adresse und das Kontaktformular (`#kontaktformular`) – für Terminwünsche und andere Anliegen.

## Mit Vanessa abstimmen, bevor es live geht

- **Baumontage**: Leistungen, Zielgruppen und FAQ sind ein Vorschlag auf Basis typischer Montagearbeiten eines
  Telekom-Partners. Bitte mit dem tatsächlichen Angebot abgleichen.
- **Services & Preise** (`services.html`, Daten in `build.py` unter `PRICES`): derzeit ausgeblendet
  (`SERVICES_LIVE = False`), weil die Preise aus dem alten Brodos-Shop nicht mehr aktuell sind. Sobald die aktuelle
  Preisliste da ist: `PRICES` anpassen, `SERVICES_LIVE = True` setzen, `services.html` wieder in `sitemap.xml`
  eintragen und neu bauen – Menü, Footer und Hero-Leiste verlinken die Seite dann automatisch.
  Bis dahin die alte URL `/services/` per `.htaccess` auf die Startseite weiterleiten (nicht auf `services.html`).
- **Reparatur**: MAMEI repariert nicht selbst im Laden, sondern schickt Geräte an eine Partnerwerkstatt. Reparatur steht
  deshalb nur am Rand (Karte „Service & Einrichtung“, FAQ) und nicht als eigene Leistung.
- **WhatsApp-Kanal**: Link in `build.py` unter `WHATSAPP_CHANNEL` eintragen und neu bauen. Dann erscheinen der Button im
  Bereich „Folge uns“, das Symbol im Footer (nur Desktop) und der Hinweis in der Datenschutzerklärung automatisch.
- **FAQ auf der Startseite**: Antworten sind allgemein gehalten, aber bitte gegenlesen (z. B. Geschäftskunden, Ablauf bei Reparaturen).
- **Leistungslisten**: insbesondere „Fernsehen über das Internet“, „Datensicherung“, „Geschäftskundenlösungen“ – nur stehen lassen, was angeboten wird.
- **Impressum**: Registergericht (Amtsgericht Fulda), HRB 7581 und USt-ID DE 165600415 stammen von der alten Website;
  auf Aktualität prüfen. Verantwortlich nach § 18 MStV ist derzeit Vanessa Meiß eingetragen.
- **Datenschutzerklärung**: Entwurf für genau diese Website (Hosting All-Inkl, Formulare per Mail, kein Tracking).
  Löschfristen (Logfiles 7 Tage, Anfragen 12 Monate) ggf. an die Praxis anpassen. AVV mit All-Inkl abschließen (im KAS abrufbar).
- **Fotos**: Das Hero-Bild (`hero-smartphone.jpg`) ist KI-generiert und zeigt das Telekom-Logo – Freigabe über das Partnerportal prüfen. Teamfoto, Beraterin-Porträt und Router-Bild stammen aus dem bisherigen Projekt. Für den Livegang
  Nutzungsrechte prüfen bzw. durch eigene Fotos ersetzen. Telekom-Partner-Logo nur in der von der Telekom freigegebenen Form verwenden.
- **Öffnungszeiten**: stehen an drei Stellen – `index.html` (Kontaktkarte), `assets/js/main.js` (`HOURS`, für den
  Live-Status) und im JSON-LD im `<head>` von `index.html`. Bei Änderungen alle drei anpassen.

## Seiten neu bauen

Die HTML-Dateien werden aus `build.py` erzeugt (gemeinsamer Header/Footer). Änderungen am Layout dort vornehmen und
`python3 build.py` ausführen. Direkt in den HTML-Dateien zu editieren geht auch, ist aber bei Header/Footer fehleranfällig.
