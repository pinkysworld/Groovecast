import os, html
W = os.path.expanduser("~/Developer/Groovecast-Website")
BASE = "https://minh.systems/Groovecast/"
STORE = "https://apps.microsoft.com/detail/9P32R76H33NL"
ICO = {
 "check": '<path d="M4 12.5l5 5L20 6.5"></path>',
 "lock": '<rect height="11" rx="2" width="14" x="5" y="10"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path>',
 "noacc": '<circle cx="12" cy="12" r="9"></circle><path d="M5.6 5.6l12.8 12.8"></path>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z M7.5 8h.01"></path>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"></rect><path d="M5 11a7 7 0 0 0 14 0M12 18v3"></path>',
 "cut": '<path d="M3 12h4l2-5 3 10 3-8 2 3h4"></path>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"></path>',
 "save": '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"></path>',
}
def svg(name): return f'<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.6" viewbox="0 0 24 24">{ICO[name]}</svg>'

T = {
"de": dict(
  lang="de", locale="de_DE", other="en", other_label="EN", other_aria="Switch to English", skip="Zum Inhalt",
  tagline="Platten &amp; Kassetten digitalisieren", nav_feat="Funktionen", nav_help="Hilfe &amp; Support",
  privacy="Datenschutz", imprint="Impressum",
  title="Groovecast – Schallplatten und Kassetten digitalisieren: MP3, FLAC, WAV",
  desc="Groovecast für Windows nimmt Schallplatten und Kassetten über USB-Plattenspieler oder Line-In auf, trennt die Titel automatisch, mindert Knacken und Rauschen und speichert FLAC, MP3 oder WAV mit Tags und Cover. Offline, Einmalkauf.",
  footer_note="Keine Cookies, keine Tracker, keine externen Skripte.",
  disclaimer="Groovecast steht in keiner Verbindung zu Herstellern von Plattenspielern, Kassettendecks oder Audio-Software. Genannte Marken gehören ihren jeweiligen Inhabern. Bitte digitalisieren Sie nur Aufnahmen, die Sie besitzen.",
),
"en": dict(
  lang="en", locale="en_US", other="de", other_label="DE", other_aria="Auf Deutsch lesen", skip="Skip to content",
  tagline="Digitize records &amp; tapes", nav_feat="Features", nav_help="Help &amp; support",
  privacy="Privacy", imprint="Legal notice",
  title="Groovecast – Vinyl &amp; Tape to MP3, FLAC and WAV for Windows",
  desc="Groovecast for Windows records vinyl and cassettes from a USB turntable or line-in, splits tracks automatically, reduces clicks and hiss and saves FLAC, MP3 or WAV with tags and cover art. Offline, one-time purchase.",
  footer_note="No cookies, no trackers, no external scripts.",
  disclaimer="Groovecast is not affiliated with any turntable, cassette deck or audio software maker. All trademarks belong to their owners. Only digitize recordings you own.",
),
}

def page(lang, name, title, desc, body, doc=False):
    t = T[lang]; pre = "" if lang == "de" else "en/"; up = "" if lang == "de" else "../"
    other_href = (up if lang == "en" else "") + ("" if t["other"] == "de" else "en/") + name
    url = BASE + pre + name
    de_url = BASE + name; en_url = BASE + "en/" + name
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FAF7F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#17120F" media="(prefers-color-scheme: dark)">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="de" href="{de_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Groovecast">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/logo.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}img/logo.png">
<link rel="stylesheet" href="{up}style.css?v=1">
</head><body{' class="document-page"' if doc else ''}><a class="skip" href="#main">{t["skip"]}</a>
<header class="top"><nav aria-label="Navigation" class="wrap"><a class="brand" href="./"><img alt="" height="40" src="{up}img/logo.png" width="40"/><span>Groovecast<small>{t["tagline"]}</small></span></a>
<div class="links"><a href="./#{'funktionen' if lang=='de' else 'features'}">{t["nav_feat"]}</a><a href="support.html">{t["nav_help"]}</a><a class="lang" href="{other_href}" hreflang="{t["other"]}" lang="{t["other"]}" aria-label="{t["other_aria"]}">{t["other_label"]}</a>
</div></nav>
</header>
<main id="main">
{body}
</main>
<footer>
<div class="wrap footer-grid"><a class="brand" href="./"><img alt="" height="32" src="{up}img/logo.png" width="32"/><span>Groovecast</span></a><div><a href="support.html">{t["nav_help"]}</a><a href="privacy.html">{t["privacy"]}</a><a href="https://minh.systems/MinhNguyenStudios/impressum.html">{t["imprint"]}</a>
</div>
</div>
<div class="wrap footer-bottom"><span>© 2026 Minh Nguyen Studios · Michel Nguyen</span><span>{t["footer_note"]}</span></div><p class="wrap" style="font-size:12px;opacity:.75;margin:8px auto">{t["disclaimer"]}</p><p style="margin:16px 0 4px"><a href="https://minh.systems/MinhNguyenStudios/" aria-label="Minh Nguyen Studios" style="display:inline-block;line-height:0;border-radius:8px;overflow:hidden;opacity:.92"><picture><source srcset="{up}img/studio-dunkel.png" media="(prefers-color-scheme: dark)"><img src="{up}img/studio-hell.png" width="200" height="47" alt="Minh Nguyen Studios" loading="lazy" style="width:200px;height:auto"></picture></a></p></footer></body></html>
'''

def card(no, icon, h, items):
    lis = "".join(f'<li style="margin:6px 0">{i}</li>' for i in items)
    return f'''<article class="feature-card">
<div class="card-top"><span class="ico">{svg(icon)}</span><span class="card-number">{no:02d}</span></div>
<h3>{h}</h3><ul style="padding-left:18px;margin:14px 0 0;color:var(--muted);font-size:14px">{lis}</ul>
</article>'''

def index(lang):
    de = lang == "de"; up = "" if de else "../"
    trust = [("check","Rohaufnahme bleibt erhalten" if de else "Raw recording always kept"),("lock","Offline" if de else "Offline"),
             ("noacc","Kein Konto, kein Abo" if de else "No account, no subscription"),("tag","Einmalkauf" if de else "One-time purchase")]
    trust_html = "".join(f"<li>{svg(i)}{l}</li>" for i, l in trust)
    if de:
        cards = [card(1,"mic","Aufnehmen",["USB-Plattenspieler, USB-Kassettenspieler, Line-In oder Audio-Interface","Pegelanzeige mit Übersteuerungswarnung","Ganze Seiten am Stück, optional Auto-Stopp am Seitenende","Aufnahme wird laufend gesichert"]),
                 card(2,"cut","Titel trennen",["Automatisch an den Pausen zwischen den Liedern","Empfindlichkeit für leise Platten und rauschende Bänder","Marken verschieben, löschen, hinzufügen","Einlauf- und Auslaufrille abschneiden"]),
                 card(3,"spark","Bereinigen",["Knacken und Knistern mindern","Bandrauschen und Plattenrauschen mindern","Vorher/Nachher vergleichen","Pegel angleichen"]),
                 card(4,"save","Speichern",["FLAC (verlustfrei), MP3 oder WAV","Album, Interpret, Titel, Jahr, Genre","Cover einbetten","Titelliste einfach einfügen"])]
        hero = f'''<p class="eyebrow"><span class="status-dot"></span>Groovecast für Windows · in Entwicklung, demnächst im Microsoft Store</p>
<h1>Platten und Kassetten <em>einfach digitalisieren.</em></h1>
<p class="lead">Seite aufnehmen, Titel automatisch trennen, Knacken und Rauschen mindern, Namen eintragen – fertig sind FLAC-, MP3- oder WAV-Dateien mit Tags und Cover.</p>
<div class="actions"><a class="btn" href="#kaufen">Testversion &amp; Preis</a><a class="text-link" href="support.html">Welche Geräte? <span aria-hidden="true">↗</span></a></div>
<p class="note">Kostenlose Testversion geplant · Einmalkauf · Kein Abo · Arbeitet offline</p>'''
        steps = ["Gerät anschließen und Pegel prüfen","Ganze Seite aufnehmen","Titelgrenzen prüfen","Knacken und Rauschen mindern","Titelliste einfügen, Cover wählen","Als FLAC, MP3 oder WAV speichern"]
        how = ("So einfach geht’s", "Sechs Schritte statt Werkzeugkasten")
        buy = ("Eine klare Entscheidung","Geplant: testen,<br/>einmal kaufen.","Groovecast ist noch in Entwicklung. Geplant ist eine Testversion mit allen Funktionen, die die ersten zwei Titel jedes Projekts speichert. Ein Einmalkauf ohne Abo soll den unbegrenzten Export freischalten.","Für Windows 10 und 11 · demnächst im Microsoft Store")
        priv = ("Deine Aufnahmen","Deine Musik bleibt auf deinem PC.","Groovecast arbeitet vollständig lokal und hat keine eigene Internetverbindung. Den Mikrofonzugriff braucht Windows für jede Aufnahme vom Line-In oder USB-Plattenspieler – er wird nur während der Aufnahme benutzt.","Mehr zum Datenschutz")
        faq = [("Welchen Plattenspieler brauche ich?","Jeden Plattenspieler mit USB-Anschluss oder einen Plattenspieler mit Vorverstärker am Line-In deines PCs. Für Windows ist ein USB-Plattenspieler ein normales Aufnahmegerät."),
               ("Geht das auch mit Kassetten?","Ja. USB-Kassettenspieler oder ein Tapedeck am Line-In. Die Rauschminderung ist auf Bandrauschen abgestimmt."),
               ("Brauche ich ein Konto oder Internet?","Nein. Nur Kauf und Lizenzprüfung laufen über den Microsoft Store.")]
        faq_h = "Häufige Fragen"
        feat_k, feat_h, fid = "Für Plattenkisten und Schuhkartons voller Kassetten", "Aufnehmen, trennen,<br/>bereinigen, speichern", "funktionen"
    else:
        cards = [card(1,"mic","Record",["USB turntable, USB cassette player, line-in or audio interface","Level meter with clipping warning","Whole sides in one go, optional auto-stop at the end of a side","Recording is saved continuously"]),
                 card(2,"cut","Split tracks",["Automatically at the gaps between songs","Sensitivity for quiet records and hissy tapes","Move, delete or add markers","Trim lead-in and run-out groove"]),
                 card(3,"spark","Clean up",["Reduce clicks and crackle","Reduce tape hiss and surface noise","Compare before/after","Even out levels"]),
                 card(4,"save","Save",["FLAC (lossless), MP3 or WAV","Album, artist, title, year, genre","Embedded cover art","Paste a track list"])]
        hero = f'''<p class="eyebrow"><span class="status-dot"></span>Groovecast for Windows · in development, coming soon to the Microsoft Store</p>
<h1>Records and tapes, <em>digitized the easy way.</em></h1>
<p class="lead">Record a side, let Groovecast split the tracks, reduce clicks and hiss, type the names – and get FLAC, MP3 or WAV files with tags and cover art.</p>
<div class="actions"><a class="btn" href="#buy">Free trial &amp; price</a><a class="text-link" href="support.html">Which devices? <span aria-hidden="true">↗</span></a></div>
<p class="note">Free trial planned · One-time purchase · No subscription · Works offline</p>'''
        steps = ["Connect your device and check the level","Record a whole side","Check the track markers","Reduce clicks and hiss","Paste the track list, pick a cover","Save as FLAC, MP3 or WAV"]
        how = ("How it works","Six steps instead of a toolbox")
        buy = ("One clear decision","The plan: try it,<br/>buy once.","Groovecast is still in development. A trial with every feature is planned; it will save the first two tracks of each project. A one-time purchase without a subscription will unlock unlimited export.","For Windows 10 and 11 · coming soon to the Microsoft Store")
        priv = ("Your recordings","Your music stays on your PC.","Groovecast works entirely locally and has no internet connection of its own. Windows calls every recording from line-in or a USB turntable “microphone access” – Groovecast uses it only while recording.","More about privacy")
        faq = [("Which turntable do I need?","Any turntable with USB, or a turntable with a preamp connected to your PC’s line-in. To Windows, a USB turntable is just a recording device."),
               ("Does it work with cassettes?","Yes – a USB cassette player or a tape deck on line-in. Noise reduction is tuned for tape hiss."),
               ("Do I need an account or internet?","No. Only purchase and license checks go through the Microsoft Store.")]
        faq_h = "Frequently asked questions"
        feat_k, feat_h, fid = "For crates of records and shoeboxes of tapes", "Record, split,<br/>clean up, save", "features"
    steps_html = "".join(f'<li style="margin:12px 0;color:var(--ink)"><strong>{i+1}.</strong> {s}</li>' for i, s in enumerate(steps))
    faq_html = "".join(f"<details open><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    body = f'''<section class="hero">
<div class="wrap hero-grid">
<div class="hero-copy">
{hero}
</div>
<div class="hero-visual" style="display:flex;align-items:center;justify-content:center">
<div aria-hidden="true" class="visual-orbit"></div>
<img alt="Groovecast" src="{up}img/logo.svg" width="260" height="260" style="width:min(260px,60vw);height:auto;border-radius:56px;position:relative"/>
</div>
</div>
</section>
<div class="wrap">
<ul class="trust">{trust_html}</ul>
</div>
<section id="{fid}">
<div class="wrap">
<div class="section-heading">
<p class="kicker">{feat_k}</p>
<h2>{feat_h}</h2>
</div>
<div class="feature-grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
{"".join(cards)}
</div>
</div>
</section>
<section id="{'ablauf' if de else 'how'}">
<div class="wrap import-grid"><div>
<p class="kicker">{how[0]}</p>
<h2>{how[1]}</h2>
</div>
<div class="bank-card">
<ol style="list-style:none;padding-left:0;margin:0">{steps_html}</ol>
</div>
</div>
</section>
<section id="{'kaufen' if de else 'buy'}">
<div class="wrap">
<div class="purchase-card"><div>
<p class="kicker">{buy[0]}</p>
<h2>{buy[1]}</h2><p>{buy[2]}</p>
</div>
<div class="purchase-action"><img alt="Groovecast" height="80" src="{up}img/logo.png" width="80"/>
<p class="note">{buy[3]}</p>
</div>
</div>
</div>
</section>
<section class="privacy-section">
<div class="wrap privacy-grid">
<div aria-hidden="true" class="privacy-mark">{svg("lock")}</div><div>
<p class="kicker">{priv[0]}</p>
<h2>{priv[1]}</h2><p>{priv[2]}</p><a class="text-link" href="privacy.html">{priv[3]} <span aria-hidden="true">↗</span></a>
</div>
</div>
</section>
<section class="faq-section">
<div class="wrap faq-grid"><div>
<h2>{faq_h}</h2><a class="text-link" href="support.html">{T[lang]["nav_help"]} <span aria-hidden="true">↗</span></a>
</div><div>
{faq_html}
</div>
</div>
</section>'''
    return page(lang, "index.html", T[lang]["title"], T[lang]["desc"], body)

def doc(lang, name, title, desc, h1, sections, stand=None):
    secs = "".join(f'<section class="card doc-section">\n<h2>{h}</h2>\n{c}\n</section>\n' for h, c in sections)
    st = f"\n<p>{stand}</p>" if stand else ""
    body = f'''<div class="wrap doc">
<div>
<header class="doc-head"><h1>{h1}</h1>{st}</header>
{secs}</div>
</div>'''
    return page(lang, name, title, desc, body, doc=True)

MAIL = '<a href="mailto:mip@gmx.biz">mip@gmx.biz</a>'
def privacy(lang):
    if lang == "de":
        s = [("Verantwortlicher", f'<p>Michel Nguyen, Minh Nguyen Studios. Die vollständige Anschrift steht im <a href="https://minh.systems/MinhNguyenStudios/impressum.html">Impressum</a>. Kontakt für Datenschutzanfragen: {MAIL}.</p>'),
             ("Aufnahmen und Mikrofonzugriff", "<p>Groovecast nimmt nur vom Aufnahmegerät auf, das Sie auswählen (z. B. USB-Plattenspieler, Line-In), und nur, während Sie eine Aufnahme starten. Windows bezeichnet jeden solchen Zugriff als „Mikrofonzugriff“. Aufnahmen, Titel, Tags und Cover werden ausschließlich auf Ihrem Gerät gespeichert – im Projektordner und im Exportordner, den Sie wählen. Nichts davon wird an uns oder an Dritte übertragen. Die App enthält keinen eigenen Netzwerkzugriff.</p>"),
             ("Lokal gespeicherte Daten", "<p>Projekte liegen standardmäßig unter Dokumente\\Groovecast. Einstellungen (z. B. zuletzt gewähltes Gerät und Exportordner) speichert die App im App-Datenordner von Windows. Sie können diese Dateien jederzeit löschen; beim Deinstallieren entfernt Windows den App-Datenordner.</p>"),
             ("Microsoft Store", '<p>Wenn Sie die App über den Microsoft Store beziehen, kann sie zur Prüfung von Testversion und Kauf mit Microsoft-Store-Diensten kommunizieren. Dabei werden keine Aufnahmen oder Musikdaten übertragen. Microsoft verarbeitet Store-, Kauf- und Lizenzdaten nach den eigenen Datenschutzbestimmungen (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).</p>'),
             ("Keine Werbung, keine Analyse", "<p>Groovecast enthält keine Werbung, keine Analyse- oder Tracking-Werkzeuge und verlangt kein eigenes Konto. Windows selbst kann eigene Diagnosedaten verarbeiten; das liegt außerhalb dieser App.</p>"),
             ("Diese Website", '<p>Diese Website setzt keine Cookies, nutzt keine Tracker und lädt keine externen Skripte. Sie wird über GitHub Pages bereitgestellt; GitHub kann dabei technisch notwendige Zugriffsdaten wie die IP-Adresse verarbeiten (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub-Datenschutzerklärung</a>).</p>'),
             ("Ihre Rechte", f"<p>Da wir keine personenbezogenen Daten aus der App erhalten, können wir dazu in der Regel keine Auskunft geben. Für Anfragen zu Auskunft, Berichtigung, Löschung oder Beschwerden erreichen Sie uns unter {MAIL}. Sie haben außerdem das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren.</p>")]
        return doc(lang, "privacy.html", "Datenschutzerklärung – Groovecast", "Datenschutzerklärung der Windows-App Groovecast: Aufnahmen bleiben lokal, Mikrofonzugriff nur während der Aufnahme, keine Datenübertragung, Microsoft Store.", "Datenschutzerklärung", s, "Stand: 14. Dezember 2026")
    s = [("Controller", f'<p>Michel Nguyen, Minh Nguyen Studios. The full address is in the <a href="https://minh.systems/MinhNguyenStudios/impressum.html">legal notice</a>. Privacy contact: {MAIL}.</p>'),
         ("Recordings and microphone access", "<p>Groovecast records only from the input you select (for example a USB turntable or line-in) and only while you are recording. Windows calls any such access “microphone access”. Recordings, tracks, tags and cover art are stored only on your device – in the project folder and the export folder you choose. None of it is sent to us or to anyone else. The app has no network access of its own.</p>"),
         ("Data stored locally", "<p>Projects are stored in Documents\\Groovecast by default. Settings (for example the last device and export folder) are kept in the app’s Windows data folder. You can delete these files at any time; Windows removes the app data folder when you uninstall.</p>"),
         ("Microsoft Store", '<p>If you get the app from the Microsoft Store, it may contact Microsoft Store services to check the trial and purchase. No recordings or music data are transmitted. Microsoft processes store, purchase and license data under its own privacy statement (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).</p>'),
         ("No ads, no analytics", "<p>Groovecast contains no ads, no analytics or tracking tools and needs no account of its own. Windows itself may process its own diagnostic data; that is outside this app.</p>"),
         ("This website", '<p>This website sets no cookies, uses no trackers and loads no external scripts. It is served by GitHub Pages; GitHub may process technically necessary access data such as your IP address (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>).</p>'),
         ("Your rights", f"<p>Because we receive no personal data from the app, we usually cannot provide information about it. For access, correction, deletion or complaints, contact us at {MAIL}. You also have the right to lodge a complaint with a data protection authority.</p>")]
    return doc(lang, "privacy.html", "Privacy policy – Groovecast", "Privacy policy of the Windows app Groovecast: recordings stay local, microphone access only while recording, no data transfer, Microsoft Store.", "Privacy policy", s, "Last updated: 14 December 2026")

def support(lang):
    if lang == "de":
        s = [("So geht’s", "<ol><li>Plattenspieler oder Kassettenspieler per USB anschließen (oder ein Gerät mit Vorverstärker an den Line-In).</li><li>Groovecast starten, Gerät wählen und mit einem lauten Stück den Pegel prüfen: Die Anzeige soll nicht rot werden.</li><li>Eine ganze Seite aufnehmen. Am Seitenende kann Groovecast automatisch stoppen.</li><li>Die vorgeschlagenen Titelgrenzen prüfen und bei Bedarf verschieben.</li><li>Knacken und Rauschen mindern, vorher/nachher anhören.</li><li>Titelliste einfügen, Cover wählen und als FLAC, MP3 oder WAV speichern.</li></ol>"),
             ("Welche Geräte funktionieren?", "<p>Alles, was Windows als Aufnahmegerät anzeigt: USB-Plattenspieler, USB-Kassettenspieler, USB-Audio-Interfaces und der Line-In des PCs. Ein klassischer Plattenspieler ohne eingebauten Vorverstärker braucht einen Phono-Vorverstärker; direkt am Line-In klingt er sonst leise und dumpf.</p>"),
             ("„Windows verweigert den Zugriff“", "<p>Windows behandelt jede Aufnahme als Mikrofonzugriff. Öffnen Sie <em>Einstellungen → Datenschutz und Sicherheit → Mikrofon</em> und schalten Sie „Mikrofonzugriff“, „Apps den Zugriff auf Ihr Mikrofon erlauben“ und – falls Groovecast dort nicht einzeln aufgeführt ist – „Desktop-Apps den Zugriff auf Ihr Mikrofon erlauben“ ein.</p>"),
             ("Titel werden nicht richtig getrennt", "<p>Live-Platten und DJ-Mixe haben oft keine echten Pausen. Stellen Sie die Empfindlichkeit höher oder setzen Sie die Marken von Hand. Bei stark rauschenden Kassetten hilft die Einstellung „laut rauschend“.</p>"),
             ("Testversion und Kauf", "<p>Groovecast ist noch nicht im Microsoft Store erhältlich. Geplant sind eine Testversion mit allen Funktionen, die die ersten zwei Titel jedes Projekts speichert, und eine Vollversion als Einmalkauf ohne Abo.</p>"),
             ("Kontakt", f"<p>Fragen oder Fehler? Schreiben Sie an {MAIL}. Bitte keine Musikdateien mitschicken; eine Beschreibung mit App-Version, Gerät und den Schritten zum Fehler reicht meist.</p>")]
        return doc(lang, "support.html", "Hilfe &amp; Support – Groovecast", "Hilfe zu Groovecast: Plattenspieler und Kassettendeck anschließen, Pegel, Titeltrennung, Mikrofonzugriff, Testversion, Kontakt.", "Hilfe &amp; Support", s)
    s = [("Getting started", "<ol><li>Connect your turntable or cassette player via USB (or a device with a preamp to line-in).</li><li>Start Groovecast, choose the device and check the level with a loud passage: the meter should not turn red.</li><li>Record a whole side. Groovecast can stop automatically at the end of the side.</li><li>Check the suggested track markers and move them if needed.</li><li>Reduce clicks and hiss, compare before/after.</li><li>Paste the track list, choose a cover and save as FLAC, MP3 or WAV.</li></ol>"),
         ("Which devices work?", "<p>Anything Windows lists as a recording device: USB turntables, USB cassette players, USB audio interfaces and your PC’s line-in. A classic turntable without a built-in preamp needs a phono preamp; plugged straight into line-in it sounds quiet and dull.</p>"),
         ("“Windows denies access”", "<p>Windows treats every recording as microphone access. Open <em>Settings → Privacy &amp; security → Microphone</em> and turn on “Microphone access”, “Let apps access your microphone” and – if Groovecast is not listed individually – “Let desktop apps access your microphone”.</p>"),
         ("Tracks are not split correctly", "<p>Live albums and DJ mixes often have no real gaps. Raise the sensitivity or set markers by hand. For very hissy tapes, use the “noisy” setting.</p>"),
         ("Trial and purchase", "<p>Groovecast is not available in the Microsoft Store yet. We plan a trial with every feature that saves the first two tracks of each project, and a full version as a one-time purchase without a subscription.</p>"),
         ("Contact", f"<p>Questions or a bug? Write to {MAIL}. Please don’t attach music files; a description with app version, device and the steps that lead to the problem is usually enough.</p>")]
    return doc(lang, "support.html", "Help &amp; support – Groovecast", "Help for Groovecast: connecting turntables and tape decks, levels, track splitting, microphone access, trial, contact.", "Help &amp; support", s)

for lang in ("de", "en"):
    d = W if lang == "de" else os.path.join(W, "en")
    for name, fn in (("index.html", index), ("privacy.html", privacy), ("support.html", support)):
        open(os.path.join(d, name), "w").write(fn(lang))
open(os.path.join(W, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
urls = "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in ["index.html","support.html","privacy.html","en/index.html","en/support.html","en/privacy.html"])
open(os.path.join(W, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("ok")
