# -*- coding: utf-8 -*-
"""Druckpaket Lego4Scrum – Neustadt am Fluss. S/W-tauglich."""
import html, pathlib

OUT = pathlib.Path(__file__).parent / "lego4scrum.html"
e = html.escape

CSS = """
@font-face{font-family:Brico;font-weight:600;src:url(bricolage-grotesque-latin-600-normal.woff2)}
@font-face{font-family:Brico;font-weight:700;src:url(bricolage-grotesque-latin-700-normal.woff2)}
@font-face{font-family:Brico;font-weight:800;src:url(bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:Fig;font-weight:400;src:url(figtree-latin-400-normal.woff2)}
@font-face{font-family:Fig;font-weight:500;src:url(figtree-latin-500-normal.woff2)}
@font-face{font-family:Fig;font-weight:600;src:url(figtree-latin-600-normal.woff2)}
@font-face{font-family:Fig;font-weight:700;src:url(figtree-latin-700-normal.woff2)}
@font-face{font-family:Fig;font-weight:800;src:url(figtree-latin-800-normal.woff2)}
@page{size:A4;margin:0}
@page land{size:A4 landscape;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Fig;color:#111;font-size:10.5pt;line-height:1.38}
.page{width:210mm;height:297mm;padding:11mm 12mm;position:relative;overflow:hidden;break-after:page}
.land{page:land;width:297mm;height:210mm}
.bare{padding:0}
.a5{height:148.5mm;padding:12mm 15mm 11mm;position:relative;overflow:hidden}
.a5+.a5{border-top:1.4px dashed #333}
.a5 .szb{display:inline-block;border:1.6px solid #111;border-radius:50%;width:12mm;height:12mm;line-height:11.4mm;text-align:center;font-family:Brico;font-weight:800;font-size:12pt}
.zone{height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;border:2.5px solid #111;border-radius:5mm;padding:12mm}
h1,h2,h3,.osw{font-family:Brico;font-weight:800;margin:0;letter-spacing:-.1px}
h1{font-size:22pt;line-height:1.1}
h2{font-size:15pt;margin:0 0 3mm}
h3{font-size:12pt;margin:3mm 0 1.5mm}
.kicker{font-family:Fig;font-weight:600;font-size:9.5pt;color:#555}
.head{border-bottom:2.5px solid #111;padding-bottom:2.5mm;margin-bottom:4mm;display:flex;gap:4mm;align-items:flex-end}
.brick{position:relative;width:13mm;height:10mm;background:#111;border-radius:1.2mm;margin-top:2mm;flex:none}
.brick::before,.brick::after{content:"";position:absolute;top:-1.8mm;width:3.4mm;height:2mm;border-radius:.8mm .8mm 0 0;background:#111}
.brick::before{left:2mm}.brick::after{right:2mm}
.sign{border:1.4mm solid #111;border-radius:3mm;padding:1mm}
.sign>div{border:.6mm solid #111;border-radius:1.6mm;padding:3mm 4mm;text-align:center}
table{border-collapse:collapse;width:100%}
td,th{border:1px solid #444;padding:1.4mm 2mm;vertical-align:top;text-align:left}
th{background:#e4e4e4;font-family:Brico;font-weight:700;font-size:10pt}
.small{font-size:9pt}
.muted{color:#555}
.cut{border:1.2px dashed #333}
.grid{display:grid;gap:0}
.card{padding:4mm 4.5mm;position:relative;overflow:hidden}
.box{border:1.5px solid #111;border-radius:2mm;padding:3mm 4mm}
.tag{display:inline-block;border:1.2px solid #111;border-radius:6mm;padding:.3mm 2.5mm;font-family:Brico;font-size:9pt}
.fill{background:#111;color:#fff}
ul,ol{margin:1mm 0 1mm 5mm;padding:0}
li{margin:.4mm 0}
.foot{position:absolute;bottom:6mm;left:12mm;right:12mm;font-size:7.5pt;color:#777;display:flex;justify-content:space-between}
.say{border-left:3px solid #111;padding-left:3mm;font-style:italic}
.line{border-bottom:1px solid #888;height:7mm}
.fold{border-top:1.2px dotted #333;position:relative}
.sz{display:inline-block;border:1.2px solid #111;border-radius:50%;min-width:7.5mm;height:7.5mm;line-height:7mm;text-align:center;font-family:Brico;font-size:9pt}
.nw{white-space:nowrap}
.fold span{position:absolute;right:3mm;top:-2.6mm;background:#fff;font-size:7pt;padding:0 1mm;color:#555}
"""

pages = []
def page(inner, land=False, foot="Lego4Scrum · Neustadt am Fluss", extra=""):
    cls = ("page land" if land else "page") + (" " + extra if extra else "")
    f = f'<div class="foot"><span>{foot}</span><span>{{PN}}</span></div>' if foot else ""
    pages.append(f'<section class="{cls}">{inner}{f}</section>')

def head(title, kicker=""):
    return f'<div class="head"><div class="brick"></div><div><div class="kicker">{kicker}</div><h1>{title}</h1></div></div>'

# ---------------------------------------------------------------- Daten
# Ein gemeinsamer Product Backlog für die ganze Stadt. Die Teams wählen selbst.
VIERTEL = {
 "Gewerbegebiet": "Hier wird gearbeitet und eingekauft.",
 "Wohngebiet": "Hier wohnen viele Menschen in Mehrfamilienhäusern.",
 "Einfamilienhäuser": "Hier wohnen Familien im eigenen Haus.",
 "Infrastruktur": "Hier steht alles, was eine Stadt am Laufen hält.",
 "Park": "Hier erholt sich die ganze Stadt.",
}
# (Titel, Wer, damit …, Akzeptanzkriterien)
STORIES = [
 ("Supermarkt", "Einwohnerin", "ich in der Nähe einkaufen kann", ["große Tür (2 Steine breit)", "2 Fenster"]),
 ("Bürohaus", "Pendler", "ich nicht weit zur Arbeit fahren muss", ["3 Fensterreihen übereinander"]),
 ("Fabrik mit Schornstein", "Handwerkerin", "hier Arbeitsplätze entstehen", ["Schornstein ist höher als die Halle"]),
 ("Lagerhalle mit Tor", "Lieferfahrer", "mein Lieferwagen hineinpasst", ["Tor mindestens 4 Noppen breit"]),
 ("Windrad", "Stadtwerke", "die Stadt eigenen Strom hat", ["Turm mindestens 8 Steine hoch", "3 Flügel"]),
 ("Mehrfamilienhaus", "Mieterin", "viele Familien hier wohnen können", ["2 Stockwerke", "4 Fenster"]),
 ("Bäckerei", "Bäcker", "die Leute morgens Brezen kaufen", ["großes Schaufenster", "Tür"]),
 ("Rutsche", "Kind", "ich draußen spielen kann", ["Treppe auf der einen Seite", "Schräge auf der anderen"]),
 ("Straßenlaterne", "Spaziergänger", "es abends hell ist", ["mindestens 6 Steine hoch", "Lampe oben"]),
 ("Rathaus", "Bürgermeisterin", "die Stadt ein Zentrum hat", ["Turm in der Mitte", "breite Tür"]),
 ("Haus mit Spitzdach", "Familie", "wir ein eigenes Zuhause haben", ["Dach aus Schrägsteinen", "Tür und 2 Fenster"]),
 ("Garage", "Autofahrer", "mein Auto ein Dach hat", ["Tor mindestens 4 Noppen breit"]),
 ("Gartenzaun", "Hundebesitzerin", "mein Hund nicht wegläuft", ["mindestens 8 Noppen lang"]),
 ("Baum", "Opa", "wir im Sommer Schatten haben", ["brauner Stamm", "grüne Krone"]),
 ("Brunnen", "Nachbarin", "wir uns im Sommer abkühlen können", ["Becken mit Rand", "Wasser in Blau"]),
 ("Klinik", "Ärztin", "Kranke versorgt werden", ["rotes Kreuz an der Wand", "Tür"]),
 ("Feuerwache", "Feuerwehrfrau", "unser Auto schnell herauskommt", ["großes rotes Tor"]),
 ("Ampel", "Fußgängerin", "ich sicher über die Straße komme", ["3 Lichter: rot, gelb, grün"]),
 ("Schule", "Schüler", "ich nicht weit fahren muss", ["mindestens 4 Fenster", "Tür"]),
 ("Polizei", "Polizist", "sich alle sicher fühlen", ["blaues Licht oben", "Tür"]),
 ("3 Bäume", "Spaziergänger", "es im Park schattig ist", ["jeder Baum hat Stamm und Krone"]),
 ("Fußgängerbrücke", "Joggerin", "ich über den Fluss komme", ["reicht über den ganzen Fluss"]),
 ("Parkbank", "Rentnerin", "ich mich ausruhen kann", ["Sitzfläche und Lehne"]),
 ("Fußballtor", "Jugendliche", "wir kicken können", ["2 Pfosten und eine Latte"]),
 ("Eisdiele", "Familie", "wir im Sommer Eis essen können", ["Verkaufsfenster", "Dach oder Schirm"]),
]
ICON = {"Gewerbegebiet":"▣","Wohngebiet":"▤","Einfamilienhäuser":"⌂","Infrastruktur":"✚","Park":"♣"}

# ---------------------------------------------------------------- Seite 1: Überblick & Druckliste
p = head("Lego4Scrum: Wir bauen Neustadt am Fluss", "Überblick für die Lehrkraft · 12. Klasse · 90 min")
p += """
<div style="display:grid;grid-template-columns:1.15fr 1fr;gap:6mm">
<div>
<h3>Roter Faden</h3>
<p style="margin:0">Die ganze Klasse baut <b>ein</b> Produkt: das Neubaugebiet auf dem Stadtplan. Die Teams geben sich einen Namen und holen sich aus dem gemeinsamen Product Backlog, was sie bauen wollen. Wo es in der Stadt steht, entscheiden sie selbst. Du bist <b>Bürgermeisterin = Product Owner</b>. Nur was du in der <b>Übergabe-Area</b> abnimmst, darf in die Stadt. Drei Sprints = drei „Wochen“ bis zum Einweihungsfest.</p>
<h3>Lernziele</h3>
<ol>
<li>Die SuS benennen die drei Scrum-Rollen und deren Aufgaben.</li>
<li>Die SuS beschreiben den Ablauf eines Sprints mit seinen Events und Artefakten.</li>
<li>Die SuS begründen, warum Scrum bei unklaren und sich ändernden Anforderungen hilft.</li>
</ol>
<h3>Teams</h3>
<p style="margin:0">5 Teams à 3–4 Personen, jedes mit selbst gewähltem Namen und <b>genau einem Scrum Master</b>. Teams &amp; Rollen sind der allererste Schritt, noch vor der Mail.</p>
<h3>Differenzierung in der Sicherung</h3>
<table class="small">
<tr><th>Spur</th><th>Was</th></tr>
<tr><td><b>○ Einstieg</b></td><td>Begriffskarten auf die Lege-Vorlage mit Hinweisen legen.</td></tr>
<tr><td><b>◐ Standard</b></td><td>Begriffskarten frei zum Kreislauf legen.</td></tr>
<tr><td><b>● Profi</b></td><td>Frei legen + Velocity-Karte + KI-Check (4 Fehler finden).</td></tr>
</table>
</div>
<div>
<h3>Druckliste</h3>
<table class="small">
<tr><th>Material</th><th>Seite</th><th>Anzahl</th></tr>
<tr><td>Taschenkarte (deine Sätze)</td><td>2</td><td>1×</td></tr>
<tr><td>Ablaufplan</td><td>3</td><td>1×</td></tr>
<tr><td>Mail (Aushang; Beamer: Begleitseite)</td><td>4</td><td>optional</td></tr>
<tr><td>Rollenkarten</td><td>5</td><td>1× schneiden</td></tr>
<tr><td>Teamschild (A4 quer)</td><td>6</td><td>5× (1 pro Team)</td></tr>
<tr><td>T-Shirt-Größen (Plakat)</td><td>7</td><td>1×</td></tr>
<tr><td>Product Backlog der Stadt: 25 Stories + 1 leere, je A5</td><td>8–20</td><td>1×, mittig schneiden</td></tr>
<tr><td>Definition of Done (Plakat)</td><td>21</td><td>1× (ggf. A3)</td></tr>
<tr><td>Ereigniskarten Sprint 2 / Sprint 3</td><td>22 / 23</td><td>1×</td></tr>
<tr><td>Sprint-Board: Sprint Backlog / In Arbeit / Fertig</td><td>24–26</td><td>je 5× (1 Satz pro Team)</td></tr>
<tr><td>Stadt-Punktestand (falls Tafel statt Begleitseite)</td><td>27</td><td>optional</td></tr>
<tr><td>Begriffs-Klappkarten</td><td>28–29</td><td>5× (1 Satz pro Team)</td></tr>
<tr><td>Lege-Vorlage Spur ○ (A4 quer)</td><td>30</td><td>2–3×</td></tr>
<tr><td>Profi-Karten ● (Velocity + KI-Check)</td><td>31</td><td>2–3×</td></tr>
<tr><td>Lösung Kreislauf + KI-Check</td><td>32</td><td>1–2× (Lösungsstation)</td></tr>
<tr><td>Exit-Zettel</td><td>33</td><td>Klassenstärke ÷ 4</td></tr>
</table>
<h3>Außerdem</h3>
<ul class="small">
<li>Tipp: Leere Karte „Eure Idee“ (S. 20 unten) bei Bedarf mehrfach kopieren.</li>
<li>Lego in 5 Kisten (eine pro Team) – Fenster, Türen, Schrägsteine und Grundplatten zentral als „Baumarkt“.</li>
<li>Begleitseite am Beamer: Kreislauf, Sprint-Timer mit Phase, DoD, Ereignisse, Punktestand.</li>
<li>Stadtplan auf freier Fläche (Tischgruppe/Boden), Teamtische drumherum.</li>
<li>Handy für das Foto beim Einweihungsfest.</li>
</ul>
</div>
</div>
"""
page(p)

# ---------------------------------------------------------------- Taschenkarte
PLANB = """<h3>Plan B</h3>
<table class="small"><tr><th>Wenn …</th><th>dann …</th></tr>
<tr><td>Zeit knapp nach Sprint 2</td><td>Sprint 3: Bauen 6 statt 8 (Timer in der Begleitseite anpassen). <b>Sicherung nie kürzen.</b></td></tr>
<tr><td>ein Team ist fertig</td><td>Karte „Eure Idee“ ausfüllen lassen – du sagst Ja oder Nein.</td></tr>
<tr><td>Teams bauen ohne Planning los</td><td>Im Review nur abnehmen, was im Sprint Backlog lag. Retro-Frage: „Was ist passiert?“</td></tr>
</table>"""
SAY = [
 ("Teams", "0:45", "„Bildet Teams zu 3–4 und setzt euch an einen Tisch am Stadtplan. Gebt euch einen Namen. Jedes Team bestimmt genau einen Scrum Master.“"),
 ("Mail", "0:15", "Mail der Bürgermeisterin am Beamer zeigen, stumm lesen lassen."),
 ("Kreislauf", "1:30", "„Bevor wir bauen: So arbeitet ein Scrum-Team. Wer ordnet den ersten Begriff ein?“ – Erklärung am Beamer vorlesen lassen."),
 ("Backlog", "1:00", "„In der Mitte liegt das Product Backlog der Stadt. Holt euch bis zu 6 Karten, die ihr bauen wollt. Schätzt sie wie T-Shirts: XS bis XL, 1 bis 5 Finger – alle gleichzeitig.“"),
 ("Sprint 1 Planning", "0:30", "„Ihr habt 8 Minuten Bauzeit. Welche Karten schafft ihr? Legt sie ins Sprint Backlog.“"),
 ("Sprint 1 Review", "2:30", "PO-Rolle: Gebäude in der Übergabe-Area mit DoD prüfen. „Abgenommen“ / „Noch nicht fertig, weil …“ – kurz, freundlich, konsequent."),
 ("Retro", "0:15", "„Retro: Ein Satz – was behaltet ihr, was ändert ihr?“"),
 ("Sprint 2 Start", "0:45", "Ereigniskarte vorlesen: „Der Stadtrat hat beschlossen: Jedes Haus braucht eine Wärmepumpe!“"),
 ("Sprint 2 Review", "2:30", "PO-Rolle wie oben, Wärmepumpe prüfen."),
 ("Sprint 3 Start", "0:45", "„Die Haltestellen gehören allen. Je eine Person pro Team kommt eine Minute an den Plan.“"),
 ("Einweihung", "1:30", "Foto. „Neustadt ist eröffnet!“ Punkte eintragen."),
 ("Sicherung", "0:45", "„Jetzt habt ihr Scrum erlebt. Legt den Kreislauf noch einmal – mit dem, was heute bei euch passiert ist. Erst legen, dann umklappen.“"),
 ("Plenum", "1:00", "„Was war heute anders als ‚einfach Häuser bauen‘?“ – nur mitschreiben."),
 ("Exit", "0:15", "„Zielscheibe und zwei Sätze, dann seid ihr fertig.“"),
]
total = sum(int(t.split(':')[0])*60+int(t.split(':')[1]) for _,t,_ in SAY)
mins = total/60
def taschenkarte():
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{e(c)}</td></tr>" for a,b,c in SAY)
    return f"""<div class="cut card" style="margin-bottom:5mm">
<div class="osw" style="font-size:13pt;margin-bottom:2mm">Taschenkarte: deine Sätze · Redeanteil ca. {mins:.1f} min ≈ {mins/90*100:.0f} %</div>
<table class="small" style="font-size:8.3pt"><tr><th style="width:24mm">Phase</th><th style="width:11mm">Dauer</th><th>Satz / Rolle</th></tr>{rows}</table>
<div class="small" style="margin-top:2mm"><b>Regeln:</b> Fragen zum Bauen beantwortest du als PO („Was würde ein Bürger sagen?“). Fragen zu Scrum gibst du zurück („Schaut auf eure Rollenkarte.“). Zeit sagt die Uhr, nicht du.</div>
</div>"""
p = head("Taschenkarte", "zum Ausschneiden · auf Karton kleben") + taschenkarte() + PLANB
page(p)
# fix: two cards might overflow; heights tuned below

# ---------------------------------------------------------------- Ablaufplan
PLAN = [
 ("0–4", "4", "Teams & Rollen", "Teams zu 3–4 bilden, <b>Umsetzen</b> an einen Tisch am Stadtplan, Teamnamen finden, genau einen Scrum Master bestimmen.", "verteilt Rollenkarten", "Gruppe", "Begleitseite 1, Rollenkarten, Teamschilder"),
 ("4–9", "5", "Einstieg / Problem", "Mail der Bürgermeisterin stumm am Beamer lesen.", "zeigt Mail", "Plenum", "Begleitseite 2"),
 ("9–16", "7", "Scrum-Kreislauf", "Begriffe am Beamer auf den Kreislauf ziehen (per Zuruf oder nach vorne kommen), Erklärungen lesen.", "moderiert nur", "Plenum", "Begleitseite 3"),
 ("16–22", "6", "Product Backlog & Schätzen", "Am Backlog in der Mitte bis zu 6 Karten holen, am Tisch mit T-Shirt-Größen schätzen (XS–XL = 1–5).", "PO: beantwortet Fragen", "Gruppe", "Stories, Größen-Plakat"),
 ("22–39", "17", "Sprint 1", "Planning 3 · Bauen 8 (Daily nach 4 min) · Review 4 in der Übergabe-Area · Retro 2", "PO: Review/Abnahme", "Gruppe", "Board, Begleitseite 5"),
 ("39–56", "17", "Sprint 2 + Änderung", "Ereigniskarte „Jedes Haus braucht eine Wärmepumpe“ + Wunsch Kita. Gleicher Takt.", "liest Ereignis, Review", "Gruppe", "Ereigniskarten"),
 ("56–71", "15", "Sprint 3 + Haltestellen", "Absprache + Planning 2 · Bauen 8 · Review = Einweihungsfest + Foto 3 · Retro 2", "PO, Foto", "Gruppe/Plenum", "Ereigniskarte S3"),
 ("71–85", "14", "Sicherung & Reflexion", "Kreislauf mit Klappkarten aus eigener Erfahrung legen (3 Spuren), umklappen, prüfen. Plenum: Was war anders als „einfach Häuser bauen“?", "schreibt mit", "Gruppe/Plenum", "Klappkarten, Vorlage, Profi-Karten"),
 ("85–90", "5", "Exit", "Zielscheibe + 2 Sätze", "sammelt ein", "Einzel", "Exit-Zettel"),
]
assert sum(int(r[1]) for r in PLAN) == 90
rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td><b>{c}</b></td><td>{d}</td><td>{f}</td><td>{g}</td><td>{h}</td></tr>" for a,b,c,d,f,g,h in PLAN)
p = head("Ablaufplan (90 min)", "Verlauf")
p += f"""<table class="small" style="font-size:8.4pt"><tr><th>Min</th><th>Dauer</th><th>Phase</th><th>SuS</th><th>Du</th><th>Sozialform</th><th>Material</th></tr>{rows}
<tr><td></td><td><b>90</b></td><td colspan="5">Summe</td></tr></table>
<h3>Sprint-Takt (an die Tafel)</h3>
<div style="display:flex;gap:2mm">
<div class="box" style="flex:1"><b>Planning 3′</b><br><span class="small">Karten ins Sprint Backlog legen</span></div>
<div class="box" style="flex:2"><b>Bauen 8′</b><br><span class="small">nach 4′: <b>Daily</b> im Stehen, 1 Minute, 3 Fragen</span></div>
<div class="box" style="flex:1.5"><b>Review 4′</b><br><span class="small">Übergabe-Area: PO nimmt ab oder nicht</span></div>
<div class="box" style="flex:1"><b>Retro 2′</b><br><span class="small">behalten / ändern</span></div>
</div>
<h3>Was du im Review tust</h3>
<ul class="small">
<li>Jedes Team stellt fertige Gebäude <b>mit Story-Karte</b> in die Übergabe-Area.</li>
<li>Du prüfst Akzeptanzkriterien + DoD (anheben!). Abgenommen → Team stellt es in die Stadt und trägt die Punkte ein.</li>
<li>Nicht abgenommen → zurück ins Product Backlog. Begründe in einem Satz. Ruhig streng sein – das ist der Lernmoment.</li>
<li>Nach dem Review: Punkte in der Begleitseite oder an der Tafel eintragen.</li>
</ul>

"""
page(p)

# ---------------------------------------------------------------- Mail
p = """<div style="height:100%;display:flex;flex-direction:column;justify-content:center">
<div style="border:1.5px solid #111;border-radius:2mm;padding:12mm 13mm">
<div style="display:flex;gap:5mm;align-items:center;border-bottom:2px solid #111;padding-bottom:5mm;margin-bottom:6mm">
<svg width="16mm" height="18mm" viewBox="0 0 46 52"><path d="M23 2 L43 10 V26 C43 39 34 47 23 50 C12 47 3 39 3 26 V10 Z" fill="none" stroke="#111" stroke-width="3"/><rect x="13" y="22" width="20" height="16" fill="#111"/><rect x="13" y="17" width="5" height="6" fill="#111"/><rect x="20.5" y="17" width="5" height="6" fill="#111"/><rect x="28" y="17" width="5" height="6" fill="#111"/><rect x="20" y="30" width="6" height="8" fill="#fff"/></svg>
<div><div class="osw" style="font-size:18pt">Stadt Neustadt am Fluss</div><div class="small muted">Die Bürgermeisterin · Rathausplatz 1</div></div></div>
<table style="width:auto;font-size:11pt;margin-bottom:7mm"><tr><td style="border:0;padding:0 5mm 1mm 0"><b>An</b></td><td style="border:0;padding:0 0 1mm">Baufirmen der Klasse 12</td></tr>
<tr><td style="border:0;padding:0 5mm 0 0"><b>Betreff</b></td><td style="border:0;padding:0">Dringend: Neubaugebiet bis zum Einweihungsfest</td></tr></table>
<div style="font-size:16pt;line-height:1.55">
Liebe Baufirmen,<br><br>
in <b>drei Wochen</b> feiern wir die Einweihung unseres neuen Stadtteils. Der Plan liegt bei Ihnen, das Land ist frei.<br><br>
Was unsere Bürgerinnen und Bürger genau wollen, wissen wir noch nicht ganz. Der Stadtrat tagt jede Woche und ändert gern seine Meinung.<br><br>
Deshalb möchte ich <b>nach jeder Woche etwas Fertiges sehen</b> – lieber wenig, das hält, als viel, das wackelt.<br><br>
<span class="osw">Ihre Bürgermeisterin</span>
</div></div></div>"""
page(p)

# ---------------------------------------------------------------- Viertel- und Rollenkarten
def viertel_card(name):
    sub = VIERTEL[name]
    return f"""<div class="cut card" style="height:59mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
<div style="font-size:30pt;line-height:1">{ICON[name]}</div>
<div class="osw" style="font-size:22pt">{name}</div>
<div class="small muted">{sub}</div></div>"""
def sm_card():
    return """<div class="cut card" style="height:59mm"><div class="tag fill">ROLLE</div>
<div class="osw" style="font-size:14pt;margin:.5mm 0">Scrum Master</div>
<ul style="margin-left:4mm;font-size:8.2pt;line-height:1.22">
<li>Du baust mit – und achtest auf die Sprint-Uhr.</li>
<li>Du leitest das <b>Daily</b> (1 Minute, im Stehen).</li>
<li>Du leitest die <b>Retro</b> und hältst sie fest.</li>
<li>Du holst fehlende Steine aus dem Baumarkt.</li>
<li>Du verteilst <b>keine</b> Aufgaben – das Team organisiert sich selbst.</li></ul></div>"""
def po_card():
    return """<div class="cut card" style="height:59mm"><div class="tag fill">ROLLE · LEHRKRAFT</div>
<div class="osw" style="font-size:13pt;margin:.5mm 0">Product Owner (Bürgermeisterin)</div>
<ul style="margin-left:4mm;font-size:8.2pt;line-height:1.22">
<li>Ich weiß, was die Bürger wollen.</li>
<li>Ich beantworte Fragen zu den Stories.</li>
<li>Ich nehme im Review ab – oder eben nicht.</li>
<li>Ich baue nicht mit.</li></ul></div>"""
def team_sign():
    return """<div class="cut card" style="height:42mm;display:flex;align-items:center;justify-content:center"><div class="sign" style="width:100%"><div>
<div class="small muted" style="text-align:left">Team</div>
<div style="border-bottom:1.2px solid #111;height:11mm"></div>
<div style="font-size:8.5pt;margin-top:1.5mm">Neustadt am Fluss</div></div></div></div>"""
cards = [po_card()] + [sm_card() for _ in range(5)]
p = head("Rollenkarten", "ausschneiden · genau ein Scrum Master pro Team")
p += '<div class="grid" style="grid-template-columns:repeat(3,1fr)">' + "".join(cards) + "</div>"
p += '<div class="small muted" style="margin:3mm 0">Alle im Team ohne Rollenkarte sind <b>Entwicklungsteam</b>.</div>'
page(p)

# ---------------------------------------------------------------- Teamschild A4 quer (Ortsschild)
sign = """<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div style="width:100%;border:3.2mm solid #111;border-radius:8mm;padding:3mm">
<div style="border:1.2mm solid #111;border-radius:4mm;height:132mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:10mm 16mm">
<div style="font-size:18pt;font-weight:700">Team</div>
<div style="width:100%;border-bottom:1.6px solid #111;height:30mm"></div>
<div style="font-size:18pt;font-weight:700">Neustadt am Fluss</div></div></div>
<div style="display:flex;justify-content:space-between;width:45%"><div style="width:6mm;height:14mm;background:#999"></div><div style="width:6mm;height:14mm;background:#999"></div></div></div>"""
page(sign, land=True, foot="Teamschild · pro Team 1× · Namen groß eintragen, am Teamtisch aufstellen")

# ---------------------------------------------------------------- T-Shirt-Größen
p = head("So schätzt ihr: T-Shirt-Größen", "Plakat oder Beamer · neben das Product Backlog")
p += """<p style="font-size:13pt;margin:0 0 6mm">Wie viel Arbeit steckt in einer Story? Ihr schätzt nicht in Minuten, sondern vergleicht – wie bei T-Shirts.
Alle im Team zeigen <b>gleichzeitig</b> mit den Fingern. Liegt ihr weit auseinander, erklären die beiden mit der kleinsten und der größten Zahl kurz, warum. Dann einigt ihr euch.</p>
<table style="font-size:13pt">
<tr><th style="width:22mm">Größe</th><th style="width:22mm">Punkte</th><th style="width:26mm">Finger</th><th>Bedeutet ungefähr …</th></tr>
<tr><td class="osw" style="font-size:20pt">XS</td><td>1</td><td>☝ 1</td><td>Ganz schnell erledigt, ein paar Steine.</td></tr>
<tr><td class="osw" style="font-size:20pt">S</td><td>2</td><td>✌ 2</td><td>Klein, aber man muss kurz überlegen.</td></tr>
<tr><td class="osw" style="font-size:20pt">M</td><td>3</td><td>3</td><td>Normal. Ein paar Minuten Arbeit.</td></tr>
<tr><td class="osw" style="font-size:20pt">L</td><td>4</td><td>4</td><td>Groß. Braucht mehrere Hände.</td></tr>
<tr><td class="osw" style="font-size:20pt">XL</td><td>5</td><td>🖐 5</td><td>Sehr groß. Passt sie überhaupt in einen Sprint?</td></tr>
</table>
<div class="box" style="margin-top:8mm;font-size:12pt"><b>Wichtig:</b> Die Punkte zählen erst, wenn die Bürgermeisterin abgenommen hat. Die Summe pro Sprint heißt <b>Velocity</b> – so sieht euer Team, wie viel es pro Sprint wirklich schafft.</div>
<div class="box" style="margin-top:5mm;font-size:12pt"><b>Product Backlog der Stadt:</b> Alle Story-Karten liegen gemeinsam in der Mitte. Ihr entscheidet selbst, was ihr bauen wollt und wo es in der Stadt steht, und holt euch die Karten. Was ihr nicht baut, kommt zurück in die Mitte.</div>"""
page(p)

# ---------------------------------------------------------------- User Stories (A5, zwei pro A4)
def story_a5(nr, titel="", wer="", wozu="", ak=(), blank=False):
    if blank:
        body = """<div class="osw" style="font-size:30pt;margin-top:4mm">Eure Idee</div>
<div style="font-size:15pt;margin-top:4mm;line-height:2.1">Als ______________________________ möchte ich<br>___________________________________________, damit<br>____________________________________________________.</div>
<div style="font-size:13pt;margin-top:3mm"><b>Akzeptanzkriterien:</b></div><div class="line" style="height:9mm"></div><div class="line" style="height:9mm"></div>
<div class="muted" style="font-size:11pt;margin-top:2mm">Erst bauen, wenn die Bürgermeisterin Ja sagt.</div>"""
        tag = "User Story · neu"
    else:
        akl = "".join(f"<li style='margin:1.5mm 0'>☐ &nbsp;{e(a)}</li>" for a in ak)
        body = f"""<div class="osw" style="font-size:34pt;margin-top:5mm;line-height:1.05">{e(titel)}</div>
<div style="font-size:16pt;margin-top:5mm;line-height:1.45;max-width:165mm">Als <b>{e(wer)}</b> möchte ich das, damit {e(wozu)}.</div>
<div style="font-size:12pt;margin-top:7mm"><b>Akzeptanzkriterien</b></div>
<ul style="list-style:none;margin:1mm 0 0;font-size:16pt">{akl}</ul>"""
        tag = f"User Story · Nr. {nr}"
    sizes = "".join(f'<span class="szb">{x}</span>' for x in ("XS","S","M","L","XL"))
    return f"""<div class="a5">
<span class="tag" style="font-size:11pt;padding:.6mm 3.5mm">{tag}</span>
{body}
<div style="position:absolute;bottom:11mm;left:15mm;right:15mm;display:flex;gap:4mm;align-items:stretch">
<div class="box nw" style="display:flex;align-items:center;gap:2.5mm;padding:2mm 4mm"><b style="font-size:12pt">Größe</b>{sizes}</div>
<div class="box nw" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:13pt">Sprint &nbsp;1 · 2 · 3</div>
<div class="box nw" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:13pt">☐ abgenommen</div></div>
<div style="position:absolute;top:12mm;right:15mm;font-size:9pt;color:#777">Product Backlog der Stadt</div></div>"""

cards = [story_a5(i+1, *st) for i, st in enumerate(STORIES)] + [story_a5(0, blank=True)]
for k in range(0, len(cards), 2):
    page("".join(cards[k:k+2]), extra="bare", foot=None)

# ---------------------------------------------------------------- DoD
p = """<div style="text-align:center;margin-top:6mm"><div class="kicker">Plakat · neben die Übergabe-Area</div>
<div class="osw" style="font-size:40pt;line-height:1.05">Definition of Done</div>
<div style="font-size:15pt;margin-top:2mm">Ein Gebäude ist erst <b>fertig</b>, wenn …</div></div>
<div style="margin:12mm 8mm">
<div class="box" style="margin-bottom:6mm;font-size:18pt;line-height:1.45">☐ &nbsp;<b>alle Akzeptanzkriterien</b> der Story erfüllt sind.</div>
<div class="box" style="margin-bottom:6mm;font-size:18pt;line-height:1.45">☐ &nbsp;es <b>stabil</b> ist: Die Bürgermeisterin hebt es mit einer Hand hoch – nichts fällt ab.</div>
<div class="box" style="margin-bottom:6mm;font-size:18pt;line-height:1.45">☐ &nbsp;die <b>Story-Karte</b> mit Schätzung daneben liegt.</div>
<div class="box" style="margin-bottom:6mm;font-size:18pt;line-height:1.45">☐ &nbsp;es <b>im Review</b> in der Übergabe-Area <b>abgenommen</b> wurde.</div>
</div>
<div class="osw" style="text-align:center;font-size:17pt;border-top:2px solid #111;padding-top:6mm;margin:0 8mm">
Halb fertig = nicht fertig.<br>Nicht abgenommen → zurück ins Product Backlog.</div>"""
page(p)

# ---------------------------------------------------------------- Ereigniskarten
ev = """<div class="cut card" style="height:118mm">
<div class="tag fill">EREIGNIS · START SPRINT 2 · ALLE TEAMS</div>
<div class="osw" style="font-size:22pt;margin-top:4mm">Der Stadtrat hat beschlossen: Jedes Haus braucht eine Wärmepumpe!</div>
<div style="font-size:14pt;margin-top:4mm;line-height:1.5">
Neustadt wird klimafreundlich. Ab sofort steht vor jedem <b>Gebäude</b> eine <b>Wärmepumpe</b>: ein kleiner quadratischer Block, direkt vor dem Haus.<br>
Das gilt auch für Gebäude, die schon fertig sind.<br>
<span class="small">(Bäume, Zäune, Ampeln, Laternen, Bänke usw. brauchen keine.)</span><br><br>
<b>Fürs Planning:</b> Müsst ihr etwas umbauen? Was schafft ihr trotzdem noch?</div></div>"""
kita = """<div class="cut card" style="height:118mm">
<div class="tag fill">EREIGNIS · START SPRINT 2 · NEUER WUNSCH</div>
<div class="osw" style="font-size:22pt;margin-top:4mm">Die Bürger wünschen sich eine Kita</div>
<div style="font-size:14pt;margin-top:4mm;line-height:1.5">
Als <b>Vater</b> möchte ich eine Kita, damit ich mein Kind vor der Arbeit abgeben kann.
<ul style="list-style:none;margin-left:0"><li>☐ Tür und 2 Fenster</li><li>☐ Größe schätzt das Team, das sie übernimmt</li></ul>
Welches Team übernimmt sie? Einigt euch in 1 Minute.</div></div>"""
p = head("Ereigniskarten", "Sprint 2 · vorlesen und in die Mitte legen") + ev + '<div style="height:4mm"></div>' + kita
page(p)

bus = """<div class="cut card" style="height:135mm">
<div class="tag fill">EREIGNIS · START SPRINT 3 · ALLE TEAMS ZUSAMMEN</div>
<div class="osw" style="font-size:24pt;margin-top:4mm">Die Bushaltestellen</div>
<div style="font-size:14pt;margin-top:4mm;line-height:1.5">
Als <b>Pendlerin</b> möchte ich an beiden <b>H</b> ein Wartehäuschen, damit ich im Trockenen auf den Bus warte.
<ul style="list-style:none;margin-left:0">
<li>☐ an jedem H ein Häuschen: 2 Säulen und ein Dach</li>
<li>☐ beide sehen <b>gleich</b> aus</li></ul>
<div class="box" style="margin-top:4mm;font-size:12.5pt"><b>Absprache (1 Minute, am Plan):</b> Eine Person pro Team. Klärt: Wer baut was? Wie sieht es aus? Dann zurück an die Tische.</div>
</div></div>"""
p = head("Ereigniskarte Sprint 3", "in die Mitte des Plans legen") + bus + """
<div class="box" style="margin-top:6mm"><b>Hinweis für dich:</b> Die Haltestellen zwingen die Teams, sich abzusprechen. Sehen die Häuschen verschieden aus → nicht abgenommen. In der Reflexion fragen: „Wie habt ihr euch abgesprochen?“</div>"""
page(p)

# ---------------------------------------------------------------- Sprint-Board: 3 Zonen-Seiten (A4 quer)
def zone(title, sub, extra):
    return f"""<div class="zone"><div class="brick" style="width:26mm;height:19mm;margin-bottom:8mm"></div>
<div class="osw" style="font-size:64pt;line-height:1">{title}</div>
<div style="font-size:20pt;margin-top:6mm;max-width:200mm">{sub}</div>
<div style="font-size:12pt;margin-top:12mm;color:#444">{extra}</div></div>"""
page(zone("Sprint Backlog", "Diese Karten nehmen wir uns in diesem Sprint vor.",
          "Sprint &nbsp;1 · 2 · 3 &nbsp;&nbsp;·&nbsp;&nbsp; geplante Punkte: ______"), land=True, foot="Sprint-Board · Seite 1 von 3 · pro Team")
page(zone("In Arbeit", "Daran bauen wir gerade.",
          "<b>Daily</b> (1 Minute, im Stehen): Was habe ich fertig? · Was mache ich als Nächstes? · Was hält mich auf?"), land=True, foot="Sprint-Board · Seite 2 von 3 · pro Team")
page(zone("Fertig ✔", "Nur, was die Bürgermeisterin im Review abgenommen hat.",
          "Abgenommene Punkte &nbsp;&nbsp; Sprint 1: ____ &nbsp;&nbsp; Sprint 2: ____ &nbsp;&nbsp; Sprint 3: ____"), land=True, foot="Sprint-Board · Seite 3 von 3 · pro Team")

# ---------------------------------------------------------------- Stadt-Punktestand
rows = "".join(f"<tr><td style='height:16mm;font-size:13pt'><b>Team {i}:</b> <span style='display:inline-block;width:52mm;border-bottom:1px solid #888'>&nbsp;</span></td><td></td><td></td><td></td></tr>" for i in range(1,6))
p = head("Stadt-Punktestand", "Beamer oder Tafel · nach jedem Review eintragen")
p += f"""<table style="font-size:12pt"><tr><th style="width:48%">Team</th><th>Sprint 1</th><th>Sprint 2</th><th>Sprint 3</th></tr>{rows}
<tr><td style='height:16mm;font-size:14pt'><b>Haltestellen (alle)</b></td><td style="background:#eee"></td><td style="background:#eee"></td><td></td></tr>
<tr><td style='height:18mm;font-size:16pt' class="osw">NEUSTADT GESAMT</td><td></td><td></td><td></td></tr></table>
<h3 style="margin-top:8mm">Velocity der Stadt</h3>
<svg viewBox="0 0 600 240" style="width:100%;height:80mm">
<g font-family="Fig" font-size="13">
<line x1="60" y1="210" x2="580" y2="210" stroke="#111" stroke-width="2"/><line x1="60" y1="210" x2="60" y2="15" stroke="#111" stroke-width="2"/>
{''.join(f'<line x1="60" y1="{210-i*36}" x2="580" y2="{210-i*36}" stroke="#bbb" stroke-dasharray="4 4"/>' for i in range(1,6))}
<text x="20" y="20">Pkt.</text>
<rect x="110" y="20" width="110" height="190" fill="none" stroke="#111" stroke-dasharray="6 5"/>
<rect x="260" y="20" width="110" height="190" fill="none" stroke="#111" stroke-dasharray="6 5"/>
<rect x="410" y="20" width="110" height="190" fill="none" stroke="#111" stroke-dasharray="6 5"/>
<text x="140" y="232">Sprint 1</text><text x="290" y="232">Sprint 2</text><text x="440" y="232">Sprint 3</text>
</g></svg>
<p class="small muted">Säulen mit der Gesamtsumme schraffieren. Es gibt keinen Sieger zwischen den Teams – alle bauen an derselben Stadt.</p>"""
page(p)

# ---------------------------------------------------------------- Klappkarten
TERMS = [
 ("Product Owner", "Rolle", "Weiß, was die Kunden wollen. Sagt im Review, ob etwas fertig ist.", "Die Bürgermeisterin"),
 ("Scrum Master", "Rolle", "Achtet auf Zeit und Regeln. Hilft, wenn etwas hakt.", "Die Person mit der Rollenkarte"),
 ("Entwicklungsteam", "Rolle", "Plant und baut. Entscheidet selbst, wer was macht.", "Ihr alle beim Bauen"),
 ("Product Backlog", "Artefakt", "Liste aller Wünsche an das Produkt. Kann sich jederzeit ändern.", "Der Kartenstapel in der Mitte"),
 ("User Story", "Artefakt", "Ein Wunsch: „Als … möchte ich …, damit …“", "Eine Karte"),
 ("Sprint Backlog", "Artefakt", "Die Wünsche, die wir in diesem Sprint schaffen wollen.", "Erste Spalte eures Boards"),
 ("Increment", "Artefakt", "Das fertige Ergebnis nach einem Sprint.", "Abgenommene Gebäude in der Stadt"),
 ("Definition of Done", "Regel", "Regel, wann etwas wirklich fertig ist.", "Das Plakat"),
 ("Sprint Planning", "Event", "Start des Sprints: Was schaffen wir?", "Die ersten 3 Minuten"),
 ("Daily Scrum", "Event", "Kurzes Treffen im Stehen: Was ist fertig? Was kommt? Was hakt?", "1 Minute mitten im Bauen"),
 ("Sprint Review", "Event", "Ergebnis zeigen, Kunde sagt Ja oder Nein.", "Abnahme in der Übergabe-Area"),
 ("Sprint Retrospektive", "Event", "Wie haben wir zusammengearbeitet? Was behalten, was ändern?", "Behalten / ändern auf dem Board"),
]
SYM = {"Rolle":"◯ Rolle","Artefakt":"▢ Artefakt","Event":"⟳ Event","Regel":"✓ Regel"}
def klapp(t):
    name, typ, defi, bsp = t
    return f"""<div class="cut" style="height:86mm;display:flex;flex-direction:column">
<div style="height:43mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:3mm">
<div class="osw" style="font-size:19pt">{name}</div></div>
<div class="fold"><span>falten</span></div>
<div style="height:43mm;padding:3mm 4mm;transform:rotate(180deg)" class="small">
<div class="tag">{SYM[typ]}</div>
<div style="margin-top:2mm;font-size:11pt">{e(defi)}</div>
<div style="margin-top:2mm;font-size:9.5pt"><b>Heute bei uns:</b> {e(bsp)}</div></div></div>"""
for i in range(2):
    p = head("Begriffs-Klappkarten", f"Teil {i+1}/2 · ausschneiden, mittig falten · vorne Begriff, innen Erklärung")
    p += '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + "".join(klapp(t) for t in TERMS[i*6:(i+1)*6]) + "</div>"
    p += '<p class="small muted" style="margin-top:3mm">Auftrag: Legt die Karten so, wie ihr Scrum heute erlebt habt. Erst wenn alle liegen, umklappen und prüfen.</p>'
    page(p)

# ---------------------------------------------------------------- Lege-Vorlage (Spur ○) quer
def slot(x,y,w,h,hint):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="8 6"/><text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" font-size="13" fill="#555">{hint}</text>'
svg = f"""<svg viewBox="0 0 1000 560" style="width:100%;height:160mm" font-family="Fig">
<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>
{slot(20,200,180,110,"Liste aller Wünsche")}
<line x1="200" y1="255" x2="250" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
{slot(255,200,180,110,"Start: Was nehmen wir?")}
<line x1="435" y1="255" x2="485" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
{slot(490,200,180,110,"Unsere Liste für den Sprint")}
<ellipse cx="760" cy="255" rx="70" ry="160" fill="none" stroke="#111" stroke-width="2.5"/>
<line x1="670" y1="255" x2="688" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
<text x="760" y="120" text-anchor="middle" font-size="15" font-weight="700">SPRINT</text>
{slot(700,215,120,80,"kurz, im Stehen")}
<line x1="830" y1="255" x2="855" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
{slot(860,140,130,80,"Das fertige Ergebnis")}
{slot(860,290,130,80,"Zeigen &amp; abnehmen")}
{slot(860,420,130,80,"Wie arbeiten wir?")}
<line x1="925" y1="220" x2="925" y2="285" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
<line x1="925" y1="370" x2="925" y2="415" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
<path d="M860,470 C620,560 380,520 345,318" fill="none" stroke="#111" stroke-width="2.5" marker-end="url(#a)"/>
<text x="560" y="530" text-anchor="middle" font-size="14">nächster Sprint (Backlog angepasst)</text>
{slot(20,30,180,90,"Kennt die Wünsche")}
{slot(255,30,180,90,"Achtet auf Zeit &amp; Regeln")}
{slot(490,30,180,90,"Baut &amp; plant selbst")}
{slot(20,330,180,60,"Ein einzelner Wunsch")}
{slot(20,410,180,60,"Wann ist es fertig?")}
<text x="20" y="22" font-size="13" font-weight="700">Rollen:</text>
</svg>"""
p = f'<div class="head"><div><div class="kicker">Spur ○ Einstieg · Lege-Vorlage</div><h1>Unser Scrum-Kreislauf</h1></div><div class="small">Legt jede Begriffskarte auf das passende Feld. Die Hinweise helfen.</div></div>' + svg
page(p, land=True)

# ---------------------------------------------------------------- Profi-Karten
velo = """<div class="cut card" style="height:110mm">
<div class="tag fill">● PROFI · VELOCITY</div>
<div class="osw" style="font-size:17pt;margin-top:2mm">Wie schnell ist euer Team?</div>
<div style="margin-top:2mm">
<b>Velocity</b> = Summe der Punkte, die in einem Sprint <b>abgenommen</b> wurden.
<ol>
<li>Berechnet eure Velocity für Sprint 1, 2 und 3 (Sprint-Board).</li>
<li>Vergleicht <i>geplant</i> und <i>geschafft</i>. Wo lagt ihr daneben – und warum?</li>
<li>Es kämen noch 11 Punkte dazu (2 × L und 1 × M). Wie viele Sprints bräuchtet ihr noch?</li>
</ol></div>
<div class="small muted" style="position:absolute;bottom:4mm">Ergebnis: in einem Satz beim Plenum einbringen.</div></div>"""
ki = """<div class="cut card" style="height:150mm">
<div class="tag fill">● PROFI · KI-CHECK</div>
<div class="osw" style="font-size:17pt;margin-top:2mm">Eine KI hat Scrum erklärt. Vier Sätze sind falsch.</div>
<div class="box" style="margin-top:2mm;font-size:10pt;line-height:1.5;background:#f3f3f3">
<i>„Scrum ist ein agiles Vorgehen in kurzen Zyklen, den Sprints. (A) Im Sprint Planning legt der Scrum Master fest, wer im Team welche Aufgabe übernimmt. (B) Das Product Backlog ist die Liste aller Wünsche an das Produkt. (C) Im Daily Scrum berichten alle ausführlich, es dauert daher meist etwa eine Stunde. (D) Wird das Team nicht fertig, verlängert man den Sprint einfach um ein paar Tage. (E) Im Sprint Review spricht das Team darüber, wie gut es zusammengearbeitet hat. (F) Ein Increment ist das fertige, nutzbare Ergebnis eines Sprints.“</i></div>
<ol style="margin-top:2mm">
<li>Findet die 4 falschen Sätze und verbessert sie – mit einem Beispiel aus eurer Stadt.</li>
<li>Schreibt einen besseren Prompt, mit dem die KI diese Fehler nicht gemacht hätte.</li>
</ol>
<div class="small muted">Lösung bei der Lehrkraft (Lösungsseite).</div></div>"""
p = head("Profi-Karten", "Spur ● · ausschneiden") + velo + '<div style="height:3mm"></div>' + ki
page(p)

# ---------------------------------------------------------------- Lösung
def node(x,y,w,h,t,sub="",bold=True):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="{x+w/2}" y="{y+h/2+(0 if sub else 6)}" text-anchor="middle" font-size="17" font-weight="{700 if bold else 400}">{t}</text>' + (f'<text x="{x+w/2}" y="{y+h/2+20}" text-anchor="middle" font-size="12" fill="#444">{sub}</text>' if sub else "")
sol = f"""<svg viewBox="0 0 1000 560" style="width:100%;height:150mm" font-family="Fig">
<defs><marker id="b" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>
{node(20,30,180,90,"Product Owner","Kennt die Wünsche")}
{node(255,30,180,90,"Scrum Master","Zeit &amp; Regeln")}
{node(490,30,180,90,"Entwicklungsteam","Baut &amp; plant selbst")}
{node(20,200,180,110,"Product Backlog","Liste aller Wünsche")}
<line x1="200" y1="255" x2="250" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
{node(255,200,180,110,"Sprint Planning","Was nehmen wir?")}
<line x1="435" y1="255" x2="485" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
{node(490,200,180,110,"Sprint Backlog","Liste für den Sprint")}
<ellipse cx="760" cy="255" rx="70" ry="160" fill="none" stroke="#111" stroke-width="2.5"/>
<text x="760" y="120" text-anchor="middle" font-size="15" font-weight="700">SPRINT</text>
<line x1="670" y1="255" x2="688" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
{node(700,215,120,80,"Daily Scrum")}
<line x1="830" y1="255" x2="855" y2="255" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
{node(860,140,130,80,"Increment")}
{node(860,290,130,80,"Sprint Review")}
{node(860,420,130,80,"Retrospektive")}
<line x1="925" y1="220" x2="925" y2="285" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
<line x1="925" y1="370" x2="925" y2="415" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
<path d="M860,470 C620,560 380,520 345,318" fill="none" stroke="#111" stroke-width="2.5" marker-end="url(#b)"/>
<text x="560" y="530" text-anchor="middle" font-size="14">nächster Sprint (Backlog angepasst)</text>
{node(20,330,180,60,"User Story")}
{node(20,410,180,60,"Definition of Done")}
</svg>"""
p = head("Lösung: Scrum-Kreislauf + KI-Check", "Lösungsstation · für alle Spuren")
p += sol
p += """<h3>KI-Check: die vier Fehler</h3><table class="small">
<tr><th>Satz</th><th>Richtig ist …</th></tr>
<tr><td>A</td><td>Das Entwicklungsteam organisiert sich selbst. Der Scrum Master verteilt keine Aufgaben.</td></tr>
<tr><td>C</td><td>Das Daily dauert höchstens 15 Minuten – heute 1 Minute im Stehen.</td></tr>
<tr><td>D</td><td>Ein Sprint hat eine feste Länge (Timebox). Unfertiges geht zurück ins Product Backlog.</td></tr>
<tr><td>E</td><td>Das ist die Retrospektive. Im Review wird das Increment gezeigt und abgenommen.</td></tr>
<tr><td>B, F</td><td>sind richtig.</td></tr></table>"""
page(p)

# ---------------------------------------------------------------- Exit
def exitz():
    goals = ["Ich kann die drei Scrum-Rollen erklären.", "Ich kann den Ablauf eines Sprints beschreiben.", "Ich kann begründen, warum Scrum bei sich ändernden Wünschen hilft."]
    g = "".join(f"<tr><td style='font-size:8.8pt'>{x}</td>" + "".join("<td style='width:7mm;text-align:center'>○</td>" for _ in range(4)) + "</tr>" for x in goals)
    return f"""<div class="cut card" style="height:127mm">
<div class="osw" style="font-size:13pt">Exit-Zettel · Lego4Scrum</div>
<table style="margin-top:2mm"><tr><th style="font-size:8pt">Wie sicher bist du?</th><th style="font-size:8pt">--</th><th style="font-size:8pt">-</th><th style="font-size:8pt">+</th><th style="font-size:8pt">++</th></tr>{g}</table>
<div style="margin-top:3mm" class="small">Am schwierigsten war für mich …</div><div class="line"></div><div class="line"></div>
<div style="margin-top:2mm" class="small">Das nehme ich mit für ein echtes IT-Projekt …</div><div class="line"></div><div class="line"></div>
<div class="small" style="margin-top:2mm">Name (freiwillig): ______________</div></div>"""
p = head("Exit-Zettel", "4 pro Seite") + '<div class="grid" style="grid-template-columns:1fr 1fr">' + exitz()*4 + "</div>"
page(p)

doc = "".join(pg.replace("{PN}", f"S. {i+1}") for i, pg in enumerate(pages))
OUT.write_text(f"<!doctype html><html lang='de'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{doc}</body></html>", encoding="utf-8")
print(len(pages), "Seiten; Redeanteil", round(mins,1), "min")
