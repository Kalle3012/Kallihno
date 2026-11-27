#!/usr/bin/env python3
"""Adventskalender-Bauanleitung als DIN-A6-Karten (4 Karten pro A4-Blatt, zum Ausschneiden).

Alle 98 Bauschritte sind neu gezeichnet (Draufsicht, jeder Stein einzeln):
- Schritte 1–28: aus dem eigenen 3D-Modell (bilder/sNN.png)
- Schritte 29–97: neu aus der digitalen Anleitung ausgelesen und gezeichnet (bilder/nNN.png, Schublade: nNN_lade.png)
Aufruf: python3 build_a6.py && node render_a6.js
"""
from pathlib import Path
from build_neu import LEG, DAYS, KEYS, NAMES, ICON, brick_svg, n
import json
SPLIT = {int(k): v for k, v in json.loads((Path(__file__).parent / "teile_baer_schublade.json").read_text()).items()}

HERE = Path(__file__).parent
TOTAL = sum(n(s) for s in LEG)
DAY_OF = {s: d for d, st in enumerate(DAYS, 1) for s in st}

def img(s):
    if s <= 28: return [("", f"bilder/s{s:02d}.png")]
    out = [("", f"bilder/n{s:02d}.png")]
    if (HERE / f"bilder/n{s:02d}_lade.png").exists():
        out = [("Bär", out[0][1]), ("Schublade", f"bilder/n{s:02d}_lade.png")]
    return out

def parts(c, sc=0.5):
    return "".join(f'<span class="pp">{brick_svg(ICON[k], sc)}<b>{c[k]}x</b></span>' for k in KEYS if c[k])

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin:0; font-family:'Fredoka','DejaVu Sans',sans-serif; color:#2b1d12; }
.sheet { width:210mm; height:297mm; display:grid; grid-template-columns:105mm 105mm; grid-template-rows:148.5mm 148.5mm; page-break-after:always; position:relative; }
.sheet::before, .sheet::after { content:''; position:absolute; border:0 dashed #b9b9b9; z-index:5 }
.sheet::before { left:105mm; top:0; bottom:0; border-left-width:.3mm }
.sheet::after { top:148.5mm; left:0; right:0; border-top-width:.3mm }
.card { position:relative; overflow:hidden; padding:6.5mm 6.5mm 6mm; display:flex; flex-direction:column; background:#FFF9EE; }
.card .fr { position:absolute; inset:3.2mm; border:1.2mm solid #C8102E; border-radius:4mm; pointer-events:none }
.top { display:flex; align-items:center; gap:2.5mm; }
.num { background:#1F7A4D; color:#fff; font-weight:700; font-size:17pt; min-width:11mm; height:11mm; border-radius:2.5mm; display:flex; align-items:center; justify-content:center; padding:0 1.5mm }
.chip { margin-left:auto; background:#C8102E; color:#fff; font-weight:700; font-size:8.5pt; border-radius:10mm; padding:.8mm 2.6mm; white-space:nowrap }
.parts { display:flex; flex-wrap:wrap; gap:.5mm 2.2mm; flex:1 }
.pp { display:inline-flex; align-items:center; gap:.6mm; font-size:10pt }
.pp svg { height:5.2mm !important; width:auto }
.pics { flex:1; min-height:0; display:flex; flex-direction:column; gap:1.5mm; margin-top:2mm; background:#fff; border:.5mm solid #2b1d12; border-radius:2.5mm; padding:1.5mm }
.pics figure { margin:0; flex:1; min-height:0; display:flex; flex-direction:column; align-items:center }
.pics figure.small { flex:.75 }
.pics img { width:100%; flex:1; min-height:0; object-fit:contain; display:block }
.pics figcaption { font-size:7.5pt; font-weight:700; color:#C8102E; line-height:1 }
.lab { font-weight:700; color:#C8102E; font-size:10pt; margin-top:1.5mm; text-align:center }
.hint { font-size:7pt; color:#5c4a36; text-align:center; margin-top:1mm }
.day { align-items:center; text-align:center; justify-content:center; gap:2.5mm; background:#C8102E; color:#fff }
.day .fr { border-color:#fff }
.day .big { width:34mm; height:34mm; border-radius:50%; background:#fff; color:#C8102E; display:flex; flex-direction:column; align-items:center; justify-content:center }
.day .big small { font-size:12pt; font-weight:700; margin-bottom:-2mm } .day .big b { font-size:44pt; line-height:1 }
.day h2 { margin:0; font-size:15pt }
.love { font-size:10pt; line-height:1.3; font-style:italic; max-width:86mm; padding:0 2mm }
.need { background:#FFF9EE; color:#2b1d12; border-radius:3mm; padding:2mm 3mm; display:grid; grid-template-columns:1fr 1fr; gap:1.5mm 3mm; width:86mm }
.need .it { display:flex; align-items:center; gap:1.5mm; font-size:8pt; text-align:left }
.need .it b { font-size:14pt; min-width:11mm } .need .it svg { height:6mm !important; width:auto }
.day .sub { font-size:9pt }
.info h3 { margin:1mm 0 1.5mm; color:#C8102E; font-size:12pt } .info p { margin:0 0 1.6mm; font-size:8.6pt; line-height:1.3 }
.info .row { display:flex; justify-content:space-around; align-items:flex-end; margin:1mm 0 2mm; font-size:7.5pt; text-align:center }
.info .row svg { height:9mm !important; width:auto }
.cover { background:#C8102E; color:#fff; align-items:center; justify-content:center; text-align:center; gap:3mm }
.cover .fr { border-color:#fff } .cover h1 { margin:0; font-size:22pt; line-height:1.05 } .cover .s { font-size:9.5pt }
.cover .bricks { background:#FFF9EE; border-radius:3mm; padding:2.5mm 4mm; display:flex; gap:3mm } .cover .bricks svg { height:9mm !important; width:auto }
.blank { background:#fff }
.missing { flex:1; display:flex; align-items:center; justify-content:center; text-align:center; font-size:10pt; padding:4mm }
/* Packliste A4 */
.a4 { width:210mm; height:297mm; padding:14mm; page-break-after:always; background:#FFF9EE }
.a4 h1 { color:#C8102E; font-size:20pt; margin:0 0 4mm }
table.pack { width:100%; border-collapse:collapse; font-size:9.5pt } table.pack th, table.pack td { border:.3mm solid #cdb994; padding:1mm 1.5mm; text-align:center }
table.pack th { background:#C8102E; color:#fff } table.pack tr:nth-child(even) td { background:#FBF1DF } .sw svg { height:6mm !important; width:auto }
"""

def card(s, label, counts, pics, k, of):
    d = DAY_OF[s]
    if pics:
        body = f'<div class="pics"><figure><img src="{pics}"></figure></div>'
    else:
        body = '<div class="pics"><div class="missing">Letzte Steine: oben auf den Kopf setzen.<br>So, wie es auf dem Bild „Finished!“ im Heft zu sehen ist.</div></div>'
    lab = f'<div class="lab">{label}</div>' if label else ''
    return (f'<div class="card"><div class="fr"></div><div class="top"><span class="num">{s}</span><div class="parts">{parts(counts)}</div>'
            f'<span class="chip">Tag {d} · {k}/{of}</span></div>{lab}{body}'
            f'<div class="hint">Neue Steine = beige/rot · Grau = schon gebaut</div></div>')

def day_cards(st):
    items = []
    for s in st:
        if s in SPLIT:
            items.append((s, "🐻 Bär", SPLIT[s]["B"], f"bilder/n{s:02d}.png"))
            items.append((s, "🗄 Schublade", SPLIT[s]["D"], f"bilder/n{s:02d}_lade.png"))
        else:
            items.append((s, "", LEG[s], img(s)[0][1] if img(s) else None))
    return [card(s, l, c, p, i + 1, len(items)) for i, (s, l, c, p) in enumerate(items)]

LOVE = [
    "Heute beginnt unser Countdown – und jeder Tag bis Weihnachten gehört dir.",
    "Stein für Stein, so wie wir: langsam, mit Liebe und ganz fest zusammen.",
    "Du bist der schönste Grund, jeden Tag ein Türchen aufzumachen.",
    "Ein Bär ist kuschelig – aber an dich kommt er nicht heran.",
    "Danke, dass du mein Lieblingsmensch bist.",
    "Wenn du lachst, ist jeder Wintertag ein Sommertag.",
    "Mit dir passt alles zusammen – fast so gut wie diese Steine.",
    "Ich bin so stolz auf dich, jeden einzelnen Tag.",
    "Zwei Beine stehen schon. Bei dir stehe ich auch immer – egal was kommt.",
    "Du bist mein Zuhause, egal wo wir sind.",
    "Fast Halbzeit! Und ich hab mich heute schon wieder ein bisschen mehr in dich verliebt.",
    "Du machst aus ganz normalen Tagen die schönsten.",
    "Heute bekommt der Bär seinen Bauch – und du eine dicke Umarmung von mir.",
    "Mit dir ist sogar Steine sortieren romantisch.",
    "Ich hoffe, du lächelst gerade. Das steht dir nämlich am besten.",
    "Danke für jede Umarmung, jedes Lachen und jeden Kuss.",
    "Wenn ich an dich denke, wird mir warm ums Herz – ganz ohne Glühwein.",
    "Du bist mein Lieblingsgedanke am Morgen und mein letzter am Abend.",
    "Mit dir möchte ich noch ganz viele Weihnachten feiern.",
    "Jetzt bekommt der Bär einen Kopf – und ich bekomme dich nicht aus meinem.",
    "Egal wie kalt es draußen ist – bei dir ist es immer warm.",
    "Noch drei Türchen. Ich freue mich so auf Weihnachten mit dir.",
    "Morgen ist es geschafft – genau wie ich, jedes Mal, wenn du mich anlächelst.",
    "Frohe Weihnachten, mein Schatz! Dieser Bär ist für dich – und mein Herz sowieso. ♥",
]

def day_card(d, st):
    c = {k: sum(LEG[s][k] for s in st) for k in KEYS}
    need = "".join(f'<div class="it">{brick_svg(ICON[k], 0.7)}<b>{c[k]}x</b>{NAMES[k]}</div>' for k in KEYS if c[k])
    title = "Los geht's!" if d == 1 else ("Das große Finale!" if d == 24 else "Heute baust du weiter!")
    return (f'<div class="card day"><div class="fr"></div><div class="big"><small>TAG</small><b>{d}</b></div><h2>{title}</h2>'
            f'<div class="sub">Schritte {st[0]}–{st[-1]} · {sum(c.values())} Teile · {len(day_cards(st))} Karten</div>'
            f'<div class="need">{need}</div><div class="love">♥ {LOVE[d - 1]}</div></div>')

def cover():
    b = "".join(brick_svg(k, 1) for k in ("b1", "r1", "b3", "r3"))
    return (f'<div class="card cover"><div class="fr"></div><div style="font-size:20pt">✦ ❄ ✦</div><h1>Mein Bären-<br>Adventskalender</h1>'
            f'<div class="s">24 Türchen · 98 Bauschritte · {f'{TOTAL:,}'.replace(',', '.')} Steine</div><div class="bricks">{b}</div>'
            f'<div class="s" style="margin-top:3mm">Dieser Kalender gehört:<br><br>______________________</div></div>')

def info1():
    return (f'<div class="card info"><div class="fr"></div><h3>Die 4 Bausteine</h3>'
            f'<div class="row"><div>{brick_svg("b1",1)}<br>Beige einzeln</div><div>{brick_svg("r1",1)}<br>Rot einzeln</div></div>'
            f'<div class="row"><div>{brick_svg("b3",1)}<br>Beige 3er-Reihe</div><div>{brick_svg("r3",1)}<br>Rot 3er-Reihe</div></div>'
            '<p>Eine <b>3er-Reihe</b> sind drei Steine, die fest zusammenhängen. Auf den Karten sieht sie aus wie ein langer Stein mit 3 Kreisen.</p>'
            '<h3>Jeden Tag ein Türchen</h3><p>Im Tütchen sind genau die Teile für diesen Tag. Die rote <b>Tageskarte</b> sagt dir, wie viele es sind.</p></div>')

def info2():
    return ('<div class="card info"><div class="fr"></div><h3>So liest du die Karten</h3>'
            '<p>Du schaust <b>von oben</b> auf dein Modell. Jede Karte ist <b>eine neue Lage</b> Steine.</p>'
            '<p><b>Beige und Rot</b> = die neuen Steine. <b>Grau</b> = das hast du schon gebaut. So siehst du genau, wo der neue Stein hinkommt.</p>'
            '<p>Oben links steht die <b>Schritt-Nummer</b>, daneben die Steine für diese Karte.</p>'
            '<p>Ab Schritt 30 baust du nebenbei die <b>Schublade</b>: Dafür gibt es ein zweites, kleineres Bild.</p>'
            '<h3>Profi-Tricks</h3><p>Zähle die Kästchen von einer Ecke aus ab. Sortiere die Steine vorher in Schälchen.</p>'
            '<p style="font-size:7.5pt;color:#7b6a55">⚠ Mini-Bausteine: nicht für Kinder unter 3 Jahren.</p></div>')

def end():
    return ('<div class="card cover"><div class="fr"></div><div style="font-size:22pt">★ ★ ★</div><h1>Geschafft!<br>Frohe Weihnachten!</h1>'
            '<div class="s">Schieb jetzt die rote Schublade in den Bauch deines Bären.</div>'
            '<div class="s" style="margin-top:4mm">Fertig gebaut am: ____ . 12.</div></div>')

def packlist():
    rows = ""
    for d, st in enumerate(DAYS, 1):
        c = {k: sum(LEG[s][k] for s in st) for k in KEYS}
        rows += f"<tr><td><b>{d}</b></td><td>{st[0]}–{st[-1]}</td>" + "".join(f"<td>{c[k]}</td>" for k in KEYS) + f"<td><b>{sum(c.values())}</b></td><td>☐</td></tr>"
    T = {k: sum(LEG[s][k] for s in LEG) for k in KEYS}
    rows += "<tr><td><b>Σ</b></td><td>1–98</td>" + "".join(f"<td><b>{T[k]}</b></td>" for k in KEYS) + f"<td><b>{TOTAL}</b></td><td></td></tr>"
    th = "".join(f'<th><span class="sw">{brick_svg(ICON[k], .6)}</span><br>{NAMES[k]}</th>' for k in KEYS)
    return (f'<section class="a4"><h1>Packliste für die 24 Tütchen</h1><table class="pack"><tr><th>Tag</th><th>Schritte</th>{th}<th>Summe</th><th>gepackt</th></tr>{rows}</table>'
            '<p style="font-size:9.5pt">Erst alle Steine nach den 4 Sorten trennen, dann pro Tag abzählen. In jedes Tütchen kommen auch die Karten des Tages '
            '(rote Tageskarte + Schrittkarten). Karten entlang der gestrichelten Linien ausschneiden.</p></section>')

def main():
    cards = [cover(), info1(), info2()]
    for d, st in enumerate(DAYS, 1):
        cards.append(day_card(d, st)); cards += day_cards(st)
    cards.append(end())
    while len(cards) % 4: cards.append('<div class="card blank"></div>')
    sheets = "".join(f'<section class="sheet">{"".join(cards[i:i + 4])}</section>' for i in range(0, len(cards), 4))
    html = ("<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Bären-Adventskalender A6</title>"
            "<link href='https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&display=swap' rel='stylesheet'>"
            f"<style>{CSS}</style></head><body>{sheets}{packlist()}</body></html>")
    (HERE / "kalender_a6.html").write_text(html, encoding="utf-8")
    print("Karten:", len(cards), "Blätter:", len(cards) // 4 + 1)

if __name__ == "__main__":
    main()
