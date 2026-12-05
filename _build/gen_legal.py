#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Punto 13: paginas de aviso legal y privacidad de verdad.

Hasta ahora eran dos rotulos en el pie que no llevaban a ninguna parte — igual
que en la web actual. Aqui se generan como paginas reales, en los tres idiomas.

Lo que dice la politica de privacidad esta COMPROBADO sobre el codigo, no
copiado de una plantilla: este sitio no pone cookies, no carga nada de terceros
(ni las tipografias), no tiene analitica, y lo unico que guarda en el navegador
es el idioma elegido. Los huecos entre corchetes son los datos que solo puede
poner Adrian.
"""
import os, pathlib, sys

SITE = pathlib.Path(os.environ.get("SITE", pathlib.Path(__file__).resolve().parent.parent))

TEXTOS = {
    "en": {
        "legal_slug": "legal",
        "priv_slug": "privacy",
        "legal_title": "Legal notice",
        "priv_title": "Privacy policy",
        "volver": "Back to the studio →",
        "legal": """
<h2>Company</h2>
<p><strong>3dvortex KlG</strong><br />
Aemtlerstrasse 78<br />
8003 Zürich<br />
Switzerland</p>

<h2>Contact</h2>
<p><a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a><br />
<a href="tel:+41442031330">+41 44 203 13 30</a></p>

<h2>Commercial register</h2>
<p>Business identification number: CHE-259.184.257<br />
Legal form: Kollektivgesellschaft (KlG)<br />
Commercial register: CH-020-2009820-4, Commercial Register Office of the Canton of Zurich<br />
Responsible for content: 3dvortex KlG</p>

<h2>Images and content</h2>
<p>All visualizations, 3D models, photographs and texts on this site are the work
of 3D Vortex or of the architecture practices that commissioned them, and are
published with their consent. They may not be reproduced without written
permission.</p>

<h2>Liability</h2>
<p>The visualizations shown are design representations, not construction
documents or as-built records. 3D Vortex accepts no liability for decisions taken
on the basis of images published on this site.</p>
""",
        "priv": """
<p class="lede">The short version: this site does not track you. What follows is
the detail, and it describes what the site actually does — it was written by
reading the code, not copied from a template.</p>

<h2>What this site does not do</h2>
<ul>
  <li>It sets <strong>no cookies</strong>. None at all.</li>
  <li>It has <strong>no analytics</strong> and no advertising or tracking pixels.</li>
  <li>It loads <strong>nothing from third parties</strong> — the typefaces, the
  scripts and the 360° viewer are all served from this domain, so no external
  company receives your IP address by the mere act of opening the page.</li>
</ul>

<h2>What is stored in your browser</h2>
<p>One single value: the language you chose (English, German or Italian), kept so the site
opens in the same language next time. It stays in your browser, is never sent
anywhere, and clearing your browser data removes it.</p>

<h2>The contact form</h2>
<p>If you write to us through the form, the name, email address, company and
message you type are sent to us so we can reply. We use them for that and nothing
else: no newsletter, no sharing, no selling. There is no form service in between:
the message goes straight from this site to our own mailbox, hosted by Hostpoint
AG in Switzerland, and we read it as an email at info@3dvortex.ch. It is kept in
that mailbox for as long as the enquiry is live and our reply may still be
useful, and deleted after that.</p>
<p>You can write to <a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a> at any
time to ask what we hold about you, or to have it deleted.</p>

<h2>Server logs</h2>
<p>This site is hosted by Vercel Inc. (United States), which keeps standard
access logs (IP address, time, page requested) for security and troubleshooting.
We do not use them to build profiles. Opening a page therefore means your IP
address reaches a server outside Switzerland; what you type into the contact form
does not — that goes to our mailbox in Switzerland, as described above.</p>

<h2>Responsible</h2>
<p>3dvortex KlG, Aemtlerstrasse 78, 8003 Zürich, Switzerland ·
<a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a></p>

<p class="nota">Written from what this site actually does, not from a template,
and last revised on 5 December 2026. It has not been reviewed by a lawyer; before any
larger launch it is worth having it checked against the Swiss Federal Act on Data
Protection (nFADP). If we ever move the site to another host or add a service
that sees your data, this page is updated first.</p>
""",
    },
    "de": {
        "legal_slug": "impressum",
        "priv_slug": "datenschutz",
        "legal_title": "Impressum",
        "priv_title": "Datenschutzerklärung",
        "volver": "Zurück zum Studio →",
        "legal": """
<h2>Unternehmen</h2>
<p><strong>3dvortex KlG</strong><br />
Aemtlerstrasse 78<br />
8003 Zürich<br />
Schweiz</p>

<h2>Kontakt</h2>
<p><a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a><br />
<a href="tel:+41442031330">+41 44 203 13 30</a></p>

<h2>Handelsregister</h2>
<p>Unternehmens-Identifikationsnummer: CHE-259.184.257<br />
Rechtsform: Kollektivgesellschaft (KlG)<br />
Handelsregister: CH-020-2009820-4, Handelsregisteramt des Kantons Zürich<br />
Inhaltlich verantwortlich: 3dvortex KlG</p>

<h2>Bilder und Inhalte</h2>
<p>Sämtliche Visualisierungen, 3D-Modelle, Fotografien und Texte auf dieser Seite
stammen von 3D Vortex oder von den beauftragenden Architekturbüros und werden mit
deren Einverständnis veröffentlicht. Eine Vervielfältigung ohne schriftliche
Genehmigung ist nicht gestattet.</p>

<h2>Haftung</h2>
<p>Die gezeigten Visualisierungen sind Entwurfsdarstellungen, keine Ausführungs-
oder Bestandsunterlagen. 3D Vortex übernimmt keine Haftung für Entscheidungen,
die auf Grundlage der hier veröffentlichten Bilder getroffen werden.</p>
""",
        "priv": """
<p class="lede">Kurz gesagt: Diese Seite verfolgt Sie nicht. Was folgt, ist die
ausführliche Fassung — und sie beschreibt, was die Seite tatsächlich tut. Sie
wurde anhand des Codes geschrieben, nicht aus einer Vorlage übernommen.</p>

<h2>Was diese Seite nicht tut</h2>
<ul>
  <li>Sie setzt <strong>keine Cookies</strong>. Gar keine.</li>
  <li>Sie hat <strong>keine Analyse-Werkzeuge</strong> und keine Werbe- oder
  Tracking-Pixel.</li>
  <li>Sie lädt <strong>nichts von Dritten</strong> — Schriften, Skripte und der
  360°-Betrachter kommen alle von dieser Domain. Kein fremdes Unternehmen erhält
  Ihre IP-Adresse allein dadurch, dass Sie die Seite öffnen.</li>
</ul>

<h2>Was im Browser gespeichert wird</h2>
<p>Ein einziger Wert: die von Ihnen gewählte Sprache (Deutsch, Englisch oder Italienisch),
damit die Seite beim nächsten Mal in derselben Sprache öffnet. Er bleibt in Ihrem
Browser, wird nirgendwohin gesendet, und das Löschen der Browserdaten entfernt ihn.</p>

<h2>Das Kontaktformular</h2>
<p>Wenn Sie uns über das Formular schreiben, werden Name, E-Mail-Adresse, Büro und
Nachricht an uns übermittelt, damit wir antworten können. Wir verwenden sie dafür
und für nichts anderes: kein Newsletter, keine Weitergabe, kein Verkauf. Es ist
kein Formulardienst dazwischengeschaltet: Die Nachricht geht direkt von dieser
Seite an unser eigenes Postfach bei der Hostpoint AG in der Schweiz und erreicht
uns als E-Mail an info@3dvortex.ch. Sie bleibt dort, solange die Anfrage aktuell
ist und unsere Antwort noch nützlich sein kann, und wird danach gelöscht.</p>
<p>Sie können jederzeit an <a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a>
schreiben, um Auskunft oder Löschung zu verlangen.</p>

<h2>Server-Protokolle</h2>
<p>Diese Seite wird bei Vercel Inc. (USA) gehostet. Dort fallen übliche
Zugriffsprotokolle an (IP-Adresse, Zeitpunkt, aufgerufene Seite), zur Sicherheit
und Fehlersuche. Wir erstellen daraus keine Profile. Beim Aufruf einer Seite
gelangt Ihre IP-Adresse somit auf einen Server ausserhalb der Schweiz; was Sie
ins Kontaktformular schreiben, hingegen nicht — das geht, wie oben beschrieben,
an unser Postfach in der Schweiz.</p>

<h2>Verantwortlich</h2>
<p>3dvortex KlG, Aemtlerstrasse 78, 8003 Zürich, Schweiz ·
<a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a></p>

<p class="nota">Erstellt anhand dessen, was diese Seite tatsächlich tut, nicht
aus einer Vorlage, zuletzt überarbeitet am 5. Dezember 2026. Der Text wurde nicht
anwaltlich geprüft; vor einem grösseren Launch lohnt sich eine Prüfung gegen das
revidierte Datenschutzgesetz (revDSG). Sollten wir die Seite je zu einem anderen
Hoster zügeln oder einen Dienst einbinden, der Ihre Daten sieht, wird zuerst
diese Seite aktualisiert.</p>
""",
    },
    "it": {
        "legal_slug": "note-legali",
        "priv_slug": "protezione-dati",
        "legal_title": "Note legali",
        "priv_title": "Protezione dei dati",
        "volver": "Torna allo studio →",
        "legal": """
<h2>Società</h2>
<p><strong>3dvortex KlG</strong><br />
Aemtlerstrasse 78<br />
8003 Zürich<br />
Svizzera</p>

<h2>Contatti</h2>
<p><a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a><br />
<a href="tel:+41442031330">+41 44 203 13 30</a></p>

<h2>Registro di commercio</h2>
<p>Numero d'identificazione delle imprese: CHE-259.184.257<br />
Forma giuridica: società in nome collettivo (Kollektivgesellschaft, KlG)<br />
Registro di commercio: CH-020-2009820-4, Ufficio del registro di commercio del Canton Zurigo<br />
Responsabile dei contenuti: 3dvortex KlG</p>

<h2>Immagini e contenuti</h2>
<p>Tutte le visualizzazioni, i modelli 3D, le fotografie e i testi di questo sito
sono opera di 3D Vortex o degli studi di architettura che li hanno commissionati,
e sono pubblicati con il loro consenso. Non possono essere riprodotti senza
autorizzazione scritta.</p>

<h2>Responsabilità</h2>
<p>Le visualizzazioni mostrate sono rappresentazioni di progetto, non documenti
esecutivi né rilievi dello stato di fatto. 3D Vortex non si assume alcuna
responsabilità per decisioni prese sulla base delle immagini pubblicate su questo
sito.</p>
""",
        "priv": """
<p class="lede">In breve: questo sito non vi traccia. Quello che segue è il
dettaglio, e descrive ciò che il sito fa realmente: è stato scritto leggendo il
codice, non copiato da un modello.</p>

<h2>Che cosa questo sito non fa</h2>
<ul>
  <li>Non imposta <strong>alcun cookie</strong>. Nessuno.</li>
  <li>Non ha <strong>strumenti di analisi</strong> né pixel pubblicitari o di
  tracciamento.</li>
  <li>Non carica <strong>nulla da terzi</strong>: i caratteri, gli script e il
  visualizzatore 360° sono tutti serviti da questo dominio, quindi nessuna
  azienda esterna riceve il vostro indirizzo IP per il solo fatto di aprire la
  pagina.</li>
</ul>

<h2>Che cosa viene salvato nel browser</h2>
<p>Un solo valore: la lingua scelta (inglese, tedesco o italiano), perché il sito
si apra nella stessa lingua la volta successiva. Resta nel vostro browser, non
viene inviato da nessuna parte e si elimina cancellando i dati del browser.</p>

<h2>Il modulo di contatto</h2>
<p>Se ci scrivete tramite il modulo, il nome, l'indirizzo e-mail, lo studio e il
messaggio inseriti ci vengono trasmessi per potervi rispondere. Li usiamo per
questo e per nient'altro: nessuna newsletter, nessuna condivisione, nessuna
vendita. Non c'è alcun servizio di moduli intermedio: il messaggio va direttamente
da questo sito alla nostra casella di posta, ospitata da Hostpoint AG in
Svizzera, e lo leggiamo come e-mail all'indirizzo info@3dvortex.ch. Resta in
quella casella finché la richiesta è attuale e la nostra risposta può ancora
essere utile, poi viene eliminato.</p>
<p>Potete scrivere in qualsiasi momento a
<a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a> per sapere quali dati
conserviamo su di voi o per chiederne la cancellazione.</p>

<h2>Log del server</h2>
<p>Questo sito è ospitato da Vercel Inc. (Stati Uniti), che conserva i normali
log di accesso (indirizzo IP, ora, pagina richiesta) per motivi di sicurezza e
per la risoluzione dei problemi. Non li usiamo per creare profili. Aprire una
pagina significa quindi che il vostro indirizzo IP raggiunge un server fuori
dalla Svizzera; ciò che scrivete nel modulo di contatto invece no: va alla
nostra casella di posta in Svizzera, come descritto sopra.</p>

<h2>Titolare del trattamento</h2>
<p>3dvortex KlG, Aemtlerstrasse 78, 8003 Zürich, Svizzera ·
<a href="mailto:info@3dvortex.ch">info@3dvortex.ch</a></p>

<p class="nota">Scritto a partire da ciò che il sito fa realmente, non da un
modello, e rivisto l'ultima volta il 5 dicembre 2026. Non è stato verificato da un
avvocato; prima di un lancio più ampio conviene farlo controllare alla luce
della legge federale sulla protezione dei dati (nLPD). Se dovessimo trasferire
il sito presso un altro provider o aggiungere un servizio che vede i vostri
dati, questa pagina verrà aggiornata per prima.</p>
""",
    },
}

PLANTILLA = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{titulo} | 3DVORTEX</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="https://3dvortex.ch{ruta}" />
<link rel="alternate" hreflang="en" href="https://3dvortex.ch{alt_en}" />
<link rel="alternate" hreflang="de-CH" href="https://3dvortex.ch{alt_de}" />
<link rel="alternate" hreflang="it-CH" href="https://3dvortex.ch{alt_it}" />
<link rel="alternate" hreflang="x-default" href="https://3dvortex.ch{alt_en}" />
<meta name="robots" content="index,follow" />
<link rel="icon" href="/favicon.ico" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="stylesheet" href="/fonts/fonts.css"/>
{estilos}
<style>
  .doc{{max-width:720px; margin:0 auto; padding:96px 24px 120px}}
  .doc .vuelta{{font-family:var(--font-mono); font-size:11px; letter-spacing:.2em;
       text-transform:uppercase; color:var(--muted); text-decoration:none}}
  .doc .vuelta:hover{{color:var(--ink)}}
  .doc h1{{font-family:var(--font-display); font-weight:400; font-size:clamp(36px,5vw,64px);
       line-height:1.02; letter-spacing:-.02em; margin:26px 0 34px}}
  .doc h2{{font-family:var(--font-mono); font-size:11px; letter-spacing:.2em;
       text-transform:uppercase; color:var(--muted); font-weight:500; margin:40px 0 12px}}
  .doc p, .doc li{{font-size:15.5px; line-height:1.7; color:var(--ink-2)}}
  .doc ul{{padding-left:20px}}
  .doc li{{margin-bottom:8px}}
  .doc a{{color:var(--ink)}}
  .doc .lede{{font-size:18px; color:var(--ink); border-left:2px solid var(--line);
       padding-left:18px; margin-bottom:36px}}
  .doc mark{{background:#fdf1c7; color:var(--ink); padding:1px 5px; border-radius:3px}}
  .doc .nota{{margin-top:44px; padding-top:22px; border-top:1px solid var(--line);
       font-size:13.5px; color:var(--muted); font-style:italic}}
  /* La salida, repetida al final: estas paginas no tienen cabecera ni pie, y
     el Datenschutz es largo — quien termina de leer no deberia tener que subir
     del todo para volver. Misma pestana, para que el boton atras siga valiendo. */
  .doc .salida{{margin-top:56px; padding-top:22px; border-top:1px solid var(--line);
       font-family:var(--font-mono); font-size:11px; letter-spacing:.2em;
       text-transform:uppercase; color:var(--muted)}}
  .doc .salida a{{color:var(--muted); text-decoration:none}}
  .doc .salida a:hover{{color:var(--ink)}}
</style>
</head>
<body>
  <main class="doc">
    <a class="vuelta" href="{inicio}">{volver}</a>
    <h1>{titulo}</h1>
{cuerpo}
    <p class="salida"><a href="{inicio}">{volver}</a> · <a href="{otra_ruta}">{otra_titulo}</a></p>
  </main>
</body>
</html>
"""


def main():
    base = SITE / "_build" / "index.base.html"
    if not base.exists():
        print("falta la plantilla _build/index.base.html")
        sys.exit(1)
    s = base.read_text(encoding="utf-8")
    estilos = s[s.index("<style"):s.index("</style>") + len("</style>")]

    escritas = []
    PREF = {"en": "", "de": "/de", "it": "/it"}
    DESC = {
        ("legal", "en"): "Legal notice and company details of 3D Vortex, architectural "
                         "visualization studio in Zürich.",
        ("priv", "en"): "How this site handles your data: no cookies, no analytics, nothing from "
                        "third parties.",
        ("legal", "de"): "Impressum und Angaben zum Unternehmen 3D Vortex, Studio für "
                         "Architekturvisualisierung in Zürich.",
        ("priv", "de"): "Wie diese Seite mit Ihren Daten umgeht: keine Cookies, keine Analyse, "
                        "nichts von Dritten.",
        ("legal", "it"): "Note legali e dati societari di 3D Vortex, studio di visualizzazione "
                         "architettonica a Zurigo.",
        ("priv", "it"): "Come questo sito tratta i vostri dati: nessun cookie, nessuna analisi, "
                        "nulla da terzi.",
    }
    for lang, txt in TEXTOS.items():
        pref = PREF[lang]
        for clase in ("legal", "priv"):
            slug = txt[f"{clase}_slug"]
            ruta = f"{pref}/{slug}"
            alt = {l: PREF[l] + "/" + TEXTOS[l][f"{clase}_slug"] for l in TEXTOS}
            doc = PLANTILLA.format(
                lang=lang,
                titulo=txt[f"{clase}_title"],
                desc=DESC[(clase, lang)],
                ruta=ruta,
                alt_en=alt["en"], alt_de=alt["de"], alt_it=alt["it"],
                estilos=estilos,
                inicio=pref + "/" if pref else "/",
                volver=txt["volver"],
                cuerpo=txt[clase],
                # la otra pagina legal, para saltar entre las dos sin volver a la portada
                otra_ruta=pref + "/" + txt["priv_slug" if clase == "legal" else "legal_slug"],
                otra_titulo=txt["priv_title" if clase == "legal" else "legal_title"],
            )
            destino = SITE / ruta.strip("/") / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(doc, encoding="utf-8")
            escritas.append(ruta)

    print("paginas legales generadas:")
    for r in escritas:
        print("  ", r)
    print("sin huecos: ni corchetes ni resaltados.")


if __name__ == "__main__":
    main()
