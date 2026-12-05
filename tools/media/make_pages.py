"""Erzeugt HTML-Seiten für Etsy-Bilder (2000x2000) und TikTok-Frames (1080x1920)."""
import os, json
OUT = os.path.join(os.path.dirname(__file__), "html"); os.makedirs(OUT, exist_ok=True)
G, GL, R, RL, INK = "#2E7D5B", "#E8F3EE", "#B5546B", "#F8E8EC", "#1d2a24"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;color:%(ink)s;width:%(w)dpx;height:%(h)dpx;overflow:hidden;
 background:%(bg)s;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:%(pad)dpx;gap:%(gap)dpx}
h1{font-size:%(h1)dpx;font-weight:800;letter-spacing:-.03em;line-height:1.02;text-align:center}
h2{font-size:%(h2)dpx;font-weight:600;text-align:center;opacity:.8;line-height:1.25}
.pill{display:inline-block;background:%(acc)s;color:#fff;border-radius:999px;padding:.35em 1em;font-weight:700;font-size:%(pill)dpx}
.win{background:#fff;border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.18);overflow:hidden;width:100%%}
.bar{height:56px;background:#f1f1f1;display:flex;align-items:center;gap:12px;padding:0 24px}
.bar i{width:16px;height:16px;border-radius:50%%;background:#ddd;display:block}
.tabs{display:flex;gap:4px;padding:0 20px;background:#f7f7f7;border-top:1px solid #e5e5e5}
.tabs span{font-size:22px;padding:12px 20px;color:#777}.tabs span.on{background:#fff;color:%(acc)s;font-weight:700;border-bottom:4px solid %(acc)s}
table{border-collapse:collapse;width:100%%;font-size:%(td)dpx}
th{background:%(acc)s;color:#fff;font-weight:700;padding:.55em .7em;text-align:left}
td,th{white-space:nowrap}
td{padding:.5em .7em;border-bottom:1px solid #eee;font-variant-numeric:tabular-nums}
td.n,th.n{text-align:right}
.red{background:#F8C9C4}.yel{background:#FFE7A8}.neg{color:#C0392B;font-weight:700}
.prog{height:.8em;background:#eee;border-radius:99px;overflow:hidden;min-width:5em}.prog b{display:block;height:100%%;background:%(acc)s}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:36px;width:100%%}
.tile{background:#fff;border-radius:28px;padding:44px;box-shadow:0 12px 40px rgba(0,0,0,.08)}
.tile .ic{font-size:72px}.tile h3{font-size:46px;margin:14px 0 8px}.tile p{font-size:30px;opacity:.75;line-height:1.3}
.chart{display:flex;align-items:flex-end;gap:14px;height:340px;padding:30px 30px 10px}
.chart div{flex:1;display:flex;gap:4px;align-items:flex-end;height:100%%}.chart u{flex:1;display:block;border-radius:6px 6px 0 0;text-decoration:none}
.lbl{display:flex;gap:14px;padding:0 30px 24px}.lbl span{flex:1;text-align:center;font-size:20px;color:#888}
.big{font-size:%(big)dpx;font-weight:800;color:%(acc)s;text-align:center;line-height:1.1}
.foot{font-size:%(foot)dpx;font-weight:600;opacity:.7;text-align:center}
.hl{background:linear-gradient(transparent 55%%,%(hl)s 55%%)}
"""

def page(name, body, w, h, bg, acc, square=True):
    s = dict(ink=INK, w=w, h=h, bg=bg, acc=acc, pad=110 if square else 48, gap=56 if square else 60,
             h1=128 if square else 104, h2=50 if square else 54, pill=36, td=30 if square else 23,
             big=150 if square else 120, foot=34, hl=("#bfe3cf" if acc == G else "#f2c4cf"))
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS % s}</style></head><body>{body}</body></html>"
    open(os.path.join(OUT, name + ".html"), "w").write(html)
    return name, w, h

def win(tabs, on, inner):
    t = "".join(f"<span class='{'on' if x == on else ''}'>{x}</span>" for x in tabs)
    return f"<div class='win'><div class='bar'><i></i><i></i><i></i></div>{inner}<div class='tabs'>{t}</div></div>"

TABS = ["Start", "Buchungen", "Budget", "Jahresübersicht", "Sparziele", "Schuldenfrei"]
eur = lambda v: f"{v:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")

# Beispieldaten für die Mockups (illustrativ, wie die Beispielzeilen im Planer)
ein = [2400, 2400, 2550, 2400, 2400, 2650, 2400, 2400, 2400, 2400, 2400, 4600]
aus = [1980, 1850, 2210, 1790, 1920, 2400, 2150, 1880, 1760, 1940, 2050, 2900]
mon = ["Jan","Feb","Mär","Apr","Mai","Jun","Jul","Aug","Sep","Okt","Nov","Dez"]
mx = max(ein)
bars = "".join(f"<div><u style='height:{e/mx*100:.0f}%;background:{G}'></u><u style='height:{a/mx*100:.0f}%;background:#E7A15A'></u></div>" for e, a in zip(ein, aus))
lbl = "".join(f"<span>{m}</span>" for m in mon)
CHART = f"<div class='chart'>{bars}</div><div class='lbl'>{lbl}</div>"
k = 1500; rows = ""
for m, e, a in list(zip(mon, ein, aus))[:6]:
    k += e - a
    rows += f"<tr><td><b>{m}</b></td><td class=n>{eur(e)}</td><td class=n>{eur(a)}</td><td class=n>{eur(e-a)}</td><td class=n>{(e-a)/e:.0%}</td><td class=n>{eur(k)}</td></tr>"
JO = f"<table><tr><th>Monat</th><th class=n>Einnahmen</th><th class=n>Ausgaben</th><th class=n>Saldo</th><th class=n>Sparquote</th><th class=n>Kontostand</th></tr>{rows}</table>"

budget = [("Miete", 750, 750), ("Lebensmittel", 350, 412.80), ("Freizeit & Ausgehen", 150, 138.50),
          ("Mobilität", 120, 64.20), ("Abos & Streaming", 30, 42.97), ("Kleidung", 60, 0), ("Sparen / Investieren", 200, 200)]
brow = ""
for n, b, i in budget:
    p = i / b if b else 0; cls = "red" if p > 1 else ("yel" if p >= .85 else "")
    brow += f"<tr><td>{n}</td><td class=n>{eur(b)}</td><td class=n>{eur(i)}</td><td class='n {'neg' if b-i<0 else ''}'>{eur(b-i)}</td><td class='n {cls}'>{p:.0%}</td></tr>"
BUD = f"<table><tr><th>Kategorie</th><th class=n>Budget</th><th class=n>Ist</th><th class=n>Rest</th><th class=n>Verbraucht</th></tr>{brow}</table>"

ziele = [("Notgroschen", 6000, 1500, 346.15), ("Urlaub 🌴", 1500, 300, 150), ("Neuer Laptop", 1200, 0, 109.09), ("Führerschein", 3000, 2100, 75)]
zrow = "".join(f"<tr><td>{n}</td><td class=n>{eur(z)}</td><td class=n>{eur(g)}</td><td><div class=prog><b style='width:{g/z*100:.0f}%'></b></div></td><td class=n><b>{eur(m)}</b></td></tr>" for n, z, g, m in ziele)
SPZ = f"<table><tr><th>Ziel</th><th class=n>Ziel</th><th class=n>Gespart</th><th>Fortschritt</th><th class=n>Pro Monat</th></tr>{zrow}</table>"

srow = "".join(f"<tr><td>{n}</td><td class=n>{eur(b)}</td><td class=n>{z}</td><td class=n>{eur(r)}</td><td class=n>{m}</td><td class=n>{d}</td></tr>" for n, b, z, r, m, d in
               [("Dispo", 800, "12,0 %", 100, 9, "08/2027"), ("Ratenkredit Auto", 6500, "5,9 %", 220, 33, "08/2029"), ("Handy-Ratenkauf", 360, "0,0 %", 30, 12, "11/2027")])
SCH = f"<table><tr><th>Schuld</th><th class=n>Rest</th><th class=n>Zins</th><th class=n>Rate</th><th class=n>Monate</th><th class=n>Frei am</th></tr>{srow}</table>"

AUSG = ("<table><tr><th>Monat</th><th class=n>Lena zahlte</th><th class=n>Tom zahlte</th><th>Wer zahlt an wen?</th><th class=n>Betrag</th></tr>"
        f"<tr><td><b>Jan</b></td><td class=n>{eur(1129.9)}</td><td class=n>{eur(217.8)}</td><td style='color:{R};font-weight:700'>Tom → Lena</td><td class=n><b>{eur(368.5)}</b></td></tr>"
        f"<tr><td><b>Feb</b></td><td class=n>{eur(1185.2)}</td><td class=n>{eur(402.6)}</td><td style='color:{R};font-weight:700'>Tom → Lena</td><td class=n><b>{eur(196.73)}</b></td></tr>"
        f"<tr><td><b>Mär</b></td><td class=n>{eur(1150)}</td><td class=n>{eur(890.4)}</td><td style='color:{R};font-weight:700'>Lena → Tom</td><td class=n><b>{eur(29.4)}</b></td></tr>"
        f"<tr><td><b>Apr</b></td><td class=n>{eur(1210.3)}</td><td class=n>{eur(611.5)}</td><td style='color:{G};font-weight:700'>Quitt ✓</td><td class=n>{eur(0)}</td></tr></table>")

jobs = []
SQ = 2000
# ---------- Etsy: Finanzplaner ----------
jobs.append(page("etsy_fp_1", f"<span class=pill>🇩🇪 DEUTSCH · EXCEL & GOOGLE SHEETS</span><h1>Finanzplaner <span class=hl>2027</span></h1>"
    f"<h2>Haushaltsbuch · Budget · Sparziele · Schuldenfrei-Rechner</h2>{win(TABS,'Jahresübersicht',CHART + JO)}", SQ, SQ, GL, G))
tiles = [("📒", "Buchungen", "Einnahmen & Ausgaben mit Dropdown"), ("🚦", "Budget-Ampel", "Sofort sehen, wo du drüber bist"),
         ("📊", "Jahresübersicht", "Sparquote, Kontostand & Diagramme"), ("🎯", "Sparziele", "Fortschritt + nötige Monatsrate"),
         ("⛓️‍💥", "Schuldenfrei", "Auf den Monat genau berechnet"), ("✍️", "Anleitung", "In 10 Minuten startklar")]
jobs.append(page("etsy_fp_2", "<h1 style='font-size:110px'>Was ist drin?</h1><div class=grid>" +
    "".join(f"<div class=tile><div class=ic>{i}</div><h3>{t}</h3><p>{d}</p></div>" for i, t, d in tiles) + "</div>", SQ, SQ, GL, G))
jobs.append(page("etsy_fp_3", f"<h1 style='font-size:112px'>Die Budget-<span class=hl>Ampel</span></h1><h2>Rot = drüber. Gelb = fast. Kein böses Erwachen mehr am Monatsende.</h2>{win(TABS,'Budget',BUD)}", SQ, SQ, GL, G))
jobs.append(page("etsy_fp_4", f"<h1 style='font-size:112px'>Sparziele, die du <span class=hl>erreichst</span></h1><h2>Ziel + Datum eintragen – der Planer sagt dir, wie viel du pro Monat zurücklegen musst.</h2>{win(TABS,'Sparziele',SPZ)}", SQ, SQ, GL, G))
jobs.append(page("etsy_fp_5", f"<h1 style='font-size:112px'>Wann bist <span class=hl>du</span> schuldenfrei?</h1><h2>Restschuld, Zins & Rate eintragen – Datum und Zinskosten erscheinen automatisch.</h2>{win(TABS,'Schuldenfrei',SCH)}<div class=big style='font-size:96px'>Schuldenfrei: 08/2029 🎉</div>", SQ, SQ, GL, G))
steps = [("1", "Kaufen & sofort herunterladen"), ("2", "In Excel öffnen – oder in Google Sheets importieren"), ("3", "Ausgaben eintragen. Fertig – der Rest rechnet sich selbst.")]
jobs.append(page("etsy_fp_6", "<h1 style='font-size:120px'>So einfach geht's</h1>" + "".join(
    f"<div class=tile style='width:100%;display:flex;gap:44px;align-items:center'><div class=big style='font-size:140px'>{n}</div><h3 style='font-size:58px'>{t}</h3></div>" for n, t in steps)
    + "<div class=foot>✔ Excel ✔ Google Sheets ✔ LibreOffice ✔ Mac & Windows ✔ Tablet</div>", SQ, SQ, GL, G))
# ---------- Etsy: Paare ----------
PT = ["Start", "Einstellungen", "Ausgaben", "Ausgleich", "Kategorien"]
jobs.append(page("etsy_pa_1", f"<span class=pill>🇩🇪 DEUTSCH · EXCEL & GOOGLE SHEETS</span><h1>Haushaltsbuch<br>für <span class=hl>Paare</span> 💕</h1>"
    f"<h2>Wer schuldet wem wie viel? Fair teilen – 50/50 oder nach Einkommen.</h2>{win(PT,'Ausgleich',AUSG)}", SQ, SQ, RL, R))
ptiles = [("⚖️", "Fair teilen", "50/50 oder nach Einkommen"), ("💸", "Monatsausgleich", "Einmal überweisen – quitt"),
          ("🛒", "Wer hat bezahlt?", "Gemeinsam oder nur für eine Person"), ("📊", "Kategorien", "Wofür ihr als Paar Geld ausgebt")]
jobs.append(page("etsy_pa_2", "<h1 style='font-size:110px'>Nie wieder Streit<br>ums Geld</h1><div class=grid>" +
    "".join(f"<div class=tile><div class=ic>{i}</div><h3>{t}</h3><p>{d}</p></div>" for i, t, d in ptiles) + "</div>", SQ, SQ, RL, R))
# ---------- Pinterest / Lead-Magnet ----------
jobs.append(page("pin_lite", f"<span class=pill>GRATIS DOWNLOAD</span><h1 style='font-size:120px'>Kostenloses Haushaltsbuch 2027</h1><h2>Excel & Google Sheets · auf Deutsch · rechnet automatisch</h2>{win(['Start','Einstellungen','Buchungen','Jahresübersicht'],'Jahresübersicht',CHART)}<div class=foot>Link in Bio 💚</div>", 1000, 1500, GL, G, square=False))

# ---------- TikTok-Frames (1080x1920) ----------
V = (1080, 1920)
def vt(name, body, bg=GL, acc=G): jobs.append(page(name, body, *V, bg, acc, square=False))
videos = {
 "v1": [("<h1>Ich hatte 2026 <span class=hl>keine Ahnung</span>, wo mein Geld hingeht.</h1><h2>Nie wieder. 👇</h2>", None),
        (f"<h2>Jede Ausgabe 1× eintragen…</h2>{win(TABS,'Jahresübersicht',CHART)}", None),
        (f"<h2>…und alles rechnet sich selbst.</h2>{win(TABS,'Jahresübersicht',JO)}", None),
        ("<h1 style='font-size:96px'>Finanzplaner 2027</h1><h2>auf Deutsch · Excel & Google Sheets</h2><div class=big>Link in Bio 💚</div>", None)],
 "v2": [("<h1>Die <span class=hl>Ampel</span>, die mir jeden Monat Geld spart 🚦</h1>", None),
        (f"<h2>Budget pro Kategorie festlegen</h2>{win(TABS,'Budget',BUD)}", None),
        ("<h1 style='font-size:92px'>Rot = drüber.<br>Gelb = fast.</h1><h2>Lebensmittel +62,80 € 😬<br>Abos +12,97 € 👀</h2>", None),
        ("<h1 style='font-size:96px'>Finanzplaner 2027</h1><h2>auf Deutsch · Excel & Google Sheets</h2><div class=big>Link in Bio 💚</div>", None)],
 "v3": [("<h1>Wann bin ich <span class=hl>schuldenfrei</span>? Excel sagt's mir auf den Monat genau.</h1>", None),
        (f"<h2>Restschuld, Zins, Rate eintragen</h2>{win(TABS,'Schuldenfrei',SCH)}", None),
        ("<div class=big>08/2029 🎉</div><h2>…und so viel Zinsen zahle ich bis dahin.<br>Dispo zuerst weg! 🔥</h2>", None),
        ("<h1 style='font-size:96px'>Finanzplaner 2027</h1><h2>auf Deutsch · Excel & Google Sheets</h2><div class=big>Link in Bio 💚</div>", None)],
 "v4": [("<h1>Wie viel muss ich <span class=hl>pro Monat</span> sparen für meinen Urlaub? 🌴</h1>", None),
        (f"<h2>Ziel + Datum eintragen…</h2>{win(TABS,'Sparziele',SPZ)}", None),
        ("<div class=big>150 € / Monat</div><h2>…und der Balken zeigt, wie weit du bist.</h2>", None),
        ("<h1 style='font-size:96px'>Finanzplaner 2027</h1><h2>auf Deutsch · Excel & Google Sheets</h2><div class=big>Link in Bio 💚</div>", None)],
 "v5": [("<h1>POV: Ihr streitet nie wieder darüber, <span class=hl>wer was bezahlt</span> hat 💕</h1>", "R"),
        (f"<h2>Jede Ausgabe: Wer hat gezahlt? Für wen?</h2>{win(PT,'Ausgleich',AUSG)}", "R"),
        ("<div class=big>Tom → Lena<br>368,50 €</div><h2>Einmal im Monat überweisen. Quitt. ✓</h2>", "R"),
        ("<h1 style='font-size:92px'>Haushaltsbuch für Paare</h1><h2>50/50 oder nach Einkommen</h2><div class=big>Link in Bio 💕</div>", "R")],
}
for v, frames in videos.items():
    for i, (body, theme) in enumerate(frames):
        vt(f"{v}_{i}", body, *((RL, R) if theme else (GL, G)))

# ---------- Produkt 3: Sparchallenge (Etsy) ----------
L, LL = "#6B4FBB", "#EEE9FA"
ST = ["Start", "52 Wochen", "100 Umschläge", "Mein Sparziel", "Übersicht"]
wk = "".join(f"<tr style='background:{'#BFE3CF' if i < 4 else '#fff'}'><td>{i}</td><td class=n>{eur(i)}</td><td style='text-align:center'>{'✓' if i < 4 else ''}</td><td class=n>{eur(sum(range(1, i+1)) if i < 4 else 6)}</td></tr>" for i in range(1, 8))
W52 = f"<table><tr><th>Woche</th><th class=n>Betrag</th><th>Gespart?</th><th class=n>Summe</th></tr>{wk}</table>"
def grid(f=1, done=(5, 12, 20, 37, 50, 64, 81, 99), size=34):
    cells = "".join(f"<td style='text-align:center;font-weight:700;font-size:{size}px;border:2px solid #fff;background:{'#BFE3CF' if n in done else '#F4F1FB'}'>{n*f:g}{' ✓' if n in done else ''}</td>" + ("</tr><tr>" if n % 10 == 0 and n < 100 else "") for n in range(1, 101))
    return f"<table style='table-layout:fixed'><tr>{cells}</tr></table>"
ZIEL = (f"<table><tr><th>Mein Sparziel</th><th class=n></th></tr><tr><td>Wofür?</td><td class=n><b>Urlaub Italien 🌴</b></td></tr>"
        f"<tr><td>Zielbetrag</td><td class=n>{eur(1500)}</td></tr><tr><td>Bis</td><td class=n>01.07.2027</td></tr>"
        f"<tr><td><b>Deine Rate</b></td><td class=n style='color:{L};font-weight:800'>{eur(250)} / Monat</td></tr>"
        f"<tr><td>Gespart</td><td class=n>{eur(580)}</td></tr><tr><td>Fortschritt</td><td><div class=prog><b style='width:39%;background:{L}'></b></div></td></tr></table>")
jobs.append(page("etsy_sc_1", f"<span class=pill>🇩🇪 DEUTSCH · EXCEL & GOOGLE SHEETS</span><h1>Spar&shy;challenge <span class=hl style='background:linear-gradient(transparent 55%,#D9CFF5 55%)'>2027</span></h1>"
    f"<h2>52 Wochen · 100 Umschläge · eigenes Sparziel – mit Häkchen & Fortschrittsbalken</h2>{win(ST,'100 Umschläge',grid(size=28))}", SQ, SQ, LL, L))
stiles = [("📅", "52 Wochen", "1 € mehr pro Woche = 1.378 €"), ("✉️", "100 Umschläge", "Bis zu 5.050 € – oder mit Faktor kleiner"),
          ("🎯", "Mein Sparziel", "Ziel + Datum → deine Rate"), ("📊", "Übersicht", "Alle Challenges auf einen Blick")]
jobs.append(page("etsy_sc_2", "<h1 style='font-size:110px'>Was ist drin?</h1><div class=grid>" +
    "".join(f"<div class=tile><div class=ic>{i}</div><h3>{t}</h3><p>{d}</p></div>" for i, t, d in stiles) + "</div>", SQ, SQ, LL, L))
jobs.append(page("etsy_sc_3", f"<h1 style='font-size:112px'>Häkchen setzen.<br>Zusehen, wie es wächst.</h1><h2>Jede Woche ein kleiner Betrag – am Ende 1.378 € auf dem Konto.</h2>{win(ST,'52 Wochen',W52)}", SQ, SQ, LL, L))

# ---------- Pinterest-Pins (1000x1500) ----------
def pin(name, body, bg=GL, acc=G): jobs.append(page(name, body, 1000, 1500, bg, acc, square=False))
def lst(items, acc): return ("<div class=tile style='width:100%;padding:36px 44px'>" + "".join(
    f"<p style='font-size:38px;line-height:1.35;margin:14px 0;opacity:1'><b style='color:{acc}'>{i+1}.</b> {t}</p>" for i, t in enumerate(items)) + "</div>")
FOOT = "<div class=foot>Vorlage auf Deutsch · Excel & Google Sheets</div>"
pin("pin_01", f"<span class=pill>SPARCHALLENGE</span><h1>1.378 € sparen – ohne es zu merken</h1><h2>Die 52-Wochen-Challenge: jede Woche nur 1 € mehr</h2>{win(ST,'52 Wochen',W52)}{FOOT}", LL, L)
pin("pin_02", f"<span class=pill>100-UMSCHLÄGE-CHALLENGE</span><h1>5.050 € in 100 Schritten</h1>{win(ST,'100 Umschläge',grid(size=22))}<h2>Jeden Tag ein Feld abhaken ✓</h2>{FOOT}", LL, L)
pin("pin_03", f"<span class=pill>FÜR KLEINES BUDGET</span><h1>Sparchallenge für Wenig&shy;verdiener: 1.010 €</h1>{win(ST,'100 Umschläge',grid(0.2, size=22))}<h2>Umschläge von 0,20 € bis 20 €</h2>{FOOT}", LL, L)
pin("pin_04", f"<h1>Wie viel musst du für deinen Urlaub sparen? 🌴</h1>{win(ST,'Mein Sparziel',ZIEL)}<div class=big style='font-size:96px;color:{L}'>250 € / Monat</div>{FOOT}", LL, L)
pin("pin_05", f"<span class=pill>BUDGET</span><h1>Die Budget-Ampel 🚦</h1><h2>Rot = drüber. Gelb = fast. Endlich sehen, wo das Geld bleibt.</h2>{win(TABS,'Budget',BUD)}{FOOT}")
pin("pin_06", f"<span class=pill>SCHULDENFREI</span><h1>Wann bist du schuldenfrei?</h1>{win(TABS,'Schuldenfrei',SCH)}<div class=big style='font-size:90px'>08/2029 🎉</div>{FOOT}")
pin("pin_07", f"<span class=pill>HAUSHALTSBUCH 2027</span><h1>Wohin geht eigentlich dein Geld?</h1>{win(TABS,'Jahresübersicht',CHART)}<h2>Einnahmen, Ausgaben & Sparquote – automatisch</h2>{FOOT}")
pin("pin_08", "<span class=pill>SPARTIPPS</span><h1>7 Spartipps, die wirklich funktionieren</h1>" + lst([
    "Abos einmal im Jahr kündigen & neu prüfen", "Sparrate direkt am Gehaltstag überweisen", "Einkaufsliste – und nur die",
    "Budget pro Kategorie festlegen", "Strom & Versicherungen jährlich vergleichen", "24-Stunden-Regel vor Spontankäufen",
    "Jede Ausgabe 1 Monat lang aufschreiben"], G) + "<div class=foot>Gratis Haushaltsbuch 2027 → Link 💚</div>")
pin("pin_09", "<span class=pill>GELD-REGEL</span><h1>Die 50-30-20-Regel einfach erklärt</h1>" + lst([
    "<b>50 %</b> für Fixkosten: Miete, Strom, Versicherungen, Lebensmittel", "<b>30 %</b> für Wünsche: Freizeit, Essen gehen, Shopping",
    "<b>20 %</b> zum Sparen & Schuldenabbau", "Beispiel 2.000 € netto: 1.000 / 600 / 400 €"], G) + f"{FOOT}")
pin("pin_10", "<span class=pill>NOTGROSCHEN</span><h1>Wie viel Notgroschen brauchst du?</h1>" + lst([
    "Faustregel: <b>3 Netto-Monatsgehälter</b>", "Selbstständig? Eher 6 Monate", "Getrennt vom Girokonto (Tagesgeld)",
    "Nur für echte Notfälle – nicht für Urlaub", "Mit fester Monatsrate aufbauen"], L) + "<div class=foot>Sparziel-Rechner in der Sparchallenge 2027</div>", LL, L)
pin("pin_11", f"<span class=pill>FÜR PAARE 💕</span><h1>Wer zahlt was? Nie wieder Streit ums Geld</h1>{win(PT,'Ausgleich',AUSG)}{FOOT}", RL, R)
pin("pin_12", "<span class=pill>FÜR PAARE 💕</span><h1>50/50 oder nach Einkommen teilen?</h1>" + lst([
    "<b>50/50:</b> einfach, fair bei ähnlichem Gehalt", "<b>Nach Einkommen:</b> wer mehr verdient, zahlt mehr",
    "Beispiel 2.600 € & 1.900 €: 58 % zu 42 %", "Persönliche Ausgaben zahlt jede/r selbst", "Einmal im Monat ausgleichen – fertig"], R) + f"{FOOT}", RL, R)
pin("pin_13", f"<span class=pill>SPARCHALLENGE RÜCKWÄRTS</span><h1>52 Wochen – mit dem größten Betrag anfangen</h1><h2>Im teuren Dezember nur noch 1 € pro Woche. Gleiches Ergebnis: 1.378 €.</h2>{win(ST,'52 Wochen',W52)}{FOOT}", LL, L)
pin("pin_14", "<span class=pill>BUNDLE</span><h1>Dein Finanz-Set 2027</h1><div class=grid>" + "".join(
    f"<div class=tile style='padding:34px'><div class=ic style='font-size:60px'>{i}</div><h3 style='font-size:40px'>{t}</h3><p style='font-size:26px'>{d}</p></div>"
    for i, t, d in [("📒", "Finanzplaner", "Budget, Sparziele, Schuldenfrei"), ("💕", "Haushaltsbuch Paare", "Fair teilen"),
                    ("✉️", "Sparchallenge", "52 Wochen & 100 Umschläge"), ("🇩🇪", "Auf Deutsch", "Excel & Google Sheets")]) + f"</div>{FOOT}")
pin("pin_15", f"<span class=pill>GRATIS</span><h1>Kostenloses Haushaltsbuch zum Download</h1><h2>Einnahmen & Ausgaben eintragen – der Rest rechnet sich selbst.</h2>{win(TABS,'Buchungen',JO)}<div class=foot>Excel & Google Sheets · auf Deutsch 💚</div>")

# ---------- Produkt 4: No-Buy-Jahr ----------
P, PL = "#1F6F78", "#E3F1F2"
NT = ["Start", "Meine Regeln", "No-Spend-Kalender", "Nicht gekauft", "Wunschliste", "Übersicht"]
def kal(n=14):
    marks = "✓✓✗✓✓✓✓✓✓✗✓✓✓✓"[:n]
    cells = "".join(f"<td style='text-align:center;font-weight:700;background:{'#BFE3CF' if m == '✓' else '#F8C9C4'}'>{m}</td>" for m in marks)
    heads = "".join(f"<th style='text-align:center'>{d}</th>" for d in range(1, n + 1))
    return f"<table><tr><th>Jan</th>{heads}</tr><tr><td><b>2027</b></td>{cells}</tr></table>"
NG = ("<table><tr><th>Nicht gekauft</th><th>Kategorie</th><th class=n>Preis</th></tr>"
      + "".join(f"<tr><td>{a}</td><td>{b}</td><td class=n>{eur(c)}</td></tr>" for a, b, c in [
          ("Pullover im Sale", "Kleidung", 39.99), ("Coffee to go (3×)", "Essen to go", 11.70), ("Duftkerze", "Deko", 18.90),
          ("Pizza bestellt? Selbst gekocht!", "Essen to go", 24.50), ("Kopfhörer (30-Tage-Regel)", "Technik", 129)])
      + f"<tr><td><b>Gespart</b></td><td></td><td class=n style='color:{P};font-weight:800'>{eur(224.09)}</td></tr></table>")
WL = ("<table><tr><th>Wunsch</th><th class=n>Preis</th><th>Frühestens</th><th>Entscheidung</th></tr>"
      f"<tr style='background:#BFE3CF'><td>Neue Kopfhörer</td><td class=n>{eur(129)}</td><td>01.02.</td><td>Nicht mehr gewollt ✓</td></tr>"
      f"<tr><td>Winterstiefel (kaputt)</td><td class=n>{eur(89)}</td><td>09.02.</td><td>Gekauft</td></tr>"
      f"<tr><td>Kaffeemaschine</td><td class=n>{eur(249)}</td><td>19.02.</td><td><b>noch 12 Tage</b></td></tr></table>")
HL = "style='background:linear-gradient(transparent 55%,#BFE0E3 55%)'"
jobs.append(page("etsy_nb_1", f"<span class=pill>🇩🇪 DEUTSCH · EXCEL & GOOGLE SHEETS</span><h1>Mein <span class=hl {HL}>No-Buy</span>-Jahr 2027</h1>"
    f"<h2>No-Spend-Kalender · „Nicht gekauft“-Tracker · 30-Tage-Wunschliste</h2>{win(NT,'Nicht gekauft',NG)}", SQ, SQ, PL, P))
ntiles = [("📜", "Meine Regeln", "Was ist tabu, was erlaubt – und warum"), ("📅", "No-Spend-Kalender", "365 Tage ✓ oder ✗ – mit Quote"),
          ("💪", "Nicht gekauft", "Jeder Verzicht zählt als gespart"), ("⏳", "Wunschliste", "Die 30-Tage-Regel gegen Spontankäufe")]
jobs.append(page("etsy_nb_2", "<h1 style='font-size:110px'>Was ist drin?</h1><div class=grid>" +
    "".join(f"<div class=tile><div class=ic>{i}</div><h3>{t}</h3><p>{d}</p></div>" for i, t, d in ntiles) + "</div>", SQ, SQ, PL, P))
jobs.append(page("etsy_nb_3", f"<h1 style='font-size:112px'>Jeder Tag ohne Kauf = ✓</h1><h2>Sieh schwarz auf weiß, was dein No-Buy-Jahr bringt.</h2>{win(NT,'No-Spend-Kalender',kal())}{win(NT,'Wunschliste',WL)}", SQ, SQ, PL, P))
pin("pin_16", f"<span class=pill>NO BUY 2027</span><h1>Ein Jahr nichts Unnötiges kaufen?</h1><h2>So trackst du dein No-Buy-Jahr – und siehst, wie viel es bringt.</h2>{win(NT,'Nicht gekauft',NG)}{FOOT}", PL, P)
pin("pin_17", "<span class=pill>LOW BUY YEAR</span><h1>No-Buy oder Low-Buy? Die Regeln</h1>" + lst([
    "<b>No-Buy:</b> nichts Unnötiges, nur Basics", "<b>Low-Buy:</b> weniger & bewusster (z. B. 12 Teile/Jahr)", "Regeln aufschreiben – inkl. <b>Warum</b>",
    "Ersatz erlaubt, Upgrades nicht", "Wünsche erst 30 Tage auf die Liste"], P) + f"{FOOT}", PL, P)
pin("pin_18", f"<span class=pill>30-TAGE-REGEL</span><h1>Der Trick gegen Spontankäufe</h1><h2>Wunsch aufschreiben. 30 Tage warten. Meistens willst du es dann nicht mehr.</h2>{win(NT,'Wunschliste',WL)}{FOOT}", PL, P)

# ---------- Neue TikTok-Videos (v6–v8) ----------
vt("v6_0", "<h1>Ich mache 2027 ein <span class=hl " + HL + ">No-Buy-Jahr</span>. Hier ist mein System 👇</h1>", PL, P)
vt("v6_1", f"<h2>Jeder Tag ohne Spontankauf = ✓</h2>{win(NT,'No-Spend-Kalender',kal(10))}", PL, P)
vt("v6_2", f"<h2>Alles, was ich NICHT kaufe, zählt als gespart:</h2>{win(NT,'Nicht gekauft',NG)}", PL, P)
vt("v6_3", "<h1 style='font-size:92px'>Mein No-Buy-Jahr 2027</h1><h2>Vorlage auf Deutsch · Excel & Google Sheets</h2><div class=big style='color:" + P + "'>Link in Bio 🌱</div>", PL, P)
vt("v7_0", "<h1>5.050 € sparen mit <span class=hl style='background:linear-gradient(transparent 55%,#D9CFF5 55%)'>100 Umschlägen</span> ✉️</h1><h2>…oder 1.010 €, wenn's kleiner sein soll</h2>", LL, L)
vt("v7_1", f"<h2>Jeden Tag ein Feld aussuchen & abhaken</h2>{win(ST,'100 Umschläge',grid(size=17))}", LL, L)
vt("v7_2", "<div class=big style='color:" + L + "'>8 / 100 ✓<br>368 € gespart</div><h2>Die Tabelle rechnet automatisch mit.</h2>", LL, L)
vt("v7_3", "<h1 style='font-size:92px'>Sparchallenge 2027</h1><h2>52 Wochen · 100 Umschläge · eigenes Ziel</h2><div class=big style='color:" + L + "'>Link in Bio 💜</div>", LL, L)
vt("v8_0", "<h1>Die <span class=hl " + HL + ">30-Tage-Regel</span> hat mir dieses Jahr Hunderte Euro gespart</h1>", PL, P)
vt("v8_1", f"<h2>Wunsch? Nicht kaufen – aufschreiben.</h2>{win(NT,'Wunschliste',WL)}", PL, P)
vt("v8_2", "<h1 style='font-size:92px'>Nach 30 Tagen:</h1><h2>Kopfhörer für 129 €?<br>Wollte ich gar nicht mehr. ✓</h2>", PL, P)
vt("v8_3", "<h1 style='font-size:92px'>Mein No-Buy-Jahr 2027</h1><h2>Wunschliste · No-Spend-Kalender · Tracker</h2><div class=big style='color:" + P + "'>Link in Bio 🌱</div>", PL, P)
json.dump([{"name": n, "w": w, "h": h} for n, w, h in jobs], open(os.path.join(OUT, "jobs.json"), "w"))
print(len(jobs), "Seiten")
