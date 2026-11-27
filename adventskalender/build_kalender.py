#!/usr/bin/env python3
"""Erzeugt die 24-Tage-Adventskalender-Bauanleitung (HTML -> PDF).

Grundlage: Original-Anleitung MPINPOP M7121 (Hefte M7121-1 bis -7, 26 Schritte).
Teilezahlen pro Schritt wurden aus den Teilelisten der Original-Anleitung abgelesen.
"""
from pathlib import Path

HERE = Path(__file__).parent

# Schritt: (rot 1x1, beige 1x1, rot 1x3, beige 1x3)
STEPS = {
    1: (26, 62, 4, 100), 2: (42, 117, 5, 50), 3: (54, 81, 3, 48), 4: (46, 77, 5, 50),
    5: (32, 76, 8, 52), 6: (8, 75, 4, 59), 7: (33, 54, 9, 56), 8: (45, 125, 12, 82),
    9: (61, 87, 21, 61), 10: (59, 94, 24, 57), 11: (41, 92, 15, 68), 12: (31, 82, 10, 71),
    13: (58, 115, 9, 36), 14: (16, 78, 5, 51), 15: (17, 75, 1, 81), 16: (52, 81, 18, 47),
    17: (78, 81, 29, 40), 18: (36, 93, 19, 63), 19: (63, 75, 33, 37), 20: (29, 48, 41, 40),
    21: (41, 60, 18, 67), 22: (38, 87, 2, 111), 23: (6, 78, 6, 189), 24: (12, 12, 65, 12),
    25: (5, 9, 33, 22), 26: (9, 21, 72, 20),
}

def heft(step):
    return 1 + (step - 1) // 4 if step <= 24 else 7

# 26 Original-Schritte auf 24 Tage: die zwei kleinsten Nachbar-Paare werden zusammengelegt.
DAYS = [[1], [2], [3], [4], [5], [6, 7]] + [[s] for s in range(8, 25)] + [[25, 26]]
assert len(DAYS) == 24 and sorted(sum(DAYS, [])) == list(range(1, 27))

TIPS = {
    1: "Heute geht's los! Ganz unten liegen zwei <b>Bodenplatten</b>. Die baust du zuerst. Danach legst du Ring für Ring darauf.",
    2: "Die <b>graue Farbe</b> im Bild zeigt, was du schon gebaut hast. Du baust nur die bunten Ringe darauf.",
    3: "Tipp: Erst die <b>linke</b> Säule fertig machen, dann die <b>rechte</b>. So kommst du nicht durcheinander.",
    4: "Drück jeden Ring gut fest, bevor der nächste kommt. Dann wird dein Modell schön stabil.",
    5: "Heute beginnt <b>Heft 2</b>. Die Säulen werden immer höher. Super gemacht!",
    6: "Heute gibt es <b>zwei Bilder</b>. Bau erst Bild A fertig, dann Bild B.",
    7: "Neu: Die beiden Säulen werden mit großen Ringen <b>verbunden</b>. <b>Rosa Linien</b> zeigen kleine Extra-Türmchen daneben.",
    8: "Heute beginnt <b>Heft 3</b>. Viele Ringe sind offen wie ein <b>C</b>. Das ist richtig so!",
    9: "Nimm dir Zeit. Zähl die Noppen am Rand, wenn du unsicher bist.",
    10: "Fast Halbzeit! Schau dir an, wie viel du schon gebaut hast.",
    11: "Die Ringe werden lang und schmal. Achte auf die Ecken mit den roten Steinen.",
    12: "<b>Halbzeit!</b> Heute beginnt <b>Heft 4</b>.",
    13: "Achte auf die <b>Querstange</b> in der Mitte der Ringe. Sie hält alles zusammen.",
    14: "Wieder mit Querstange. Erst den Rand bauen, dann die Stange.",
    15: "Die Ringe werden jetzt rund und groß. Toll!",
    16: "Heute beginnt <b>Heft 5</b>. Tipp: Rote und beige Teile vorher in zwei Häufchen sortieren.",
    17: "Große runde Ringe. Langsam bauen, dann passt alles.",
    18: "Heute gibt es viele <b>rote 3er-Reihen</b>.",
    19: "Heute gibt es die <b>meisten</b> roten 3er-Reihen. Das wird schön rot!",
    20: "Heute beginnt <b>Heft 6</b>. Die Ringe bekommen kleine Arme an der Seite.",
    21: "Kreuz-Ringe! Achte auf das <b>X</b> in der Mitte.",
    22: "Heute baust du zwei Säulen aus vielen kleinen Stückchen. Immer von unten nach oben.",
    23: "Heute startet das <b>rote Extra-Teil</b>. Es beginnt mit einer roten Platte.",
    24: "Das große Finale aus <b>Heft 7</b>! Heute baust du zwei Bilder und dein Modell ist fertig. Frohe Weihnachten!",
}

ICON = {
    # Neue, eigene Teile-Symbole (isometrisch)
    "r1": ("#C8102E", "#9A0C23", "#7A0A1C", 1),
    "b1": ("#F2DFB8", "#D9C08E", "#BFA572", 1),
    "r3": ("#C8102E", "#9A0C23", "#7A0A1C", 3),
    "b3": ("#F2DFB8", "#D9C08E", "#BFA572", 3),
}

def brick_svg(kind, scale=1.0):
    top, left, right, n = ICON[kind]
    u = 22  # Kantenlänge pro Noppe
    h = 22  # Höhe
    # Isometrie: x nach rechts-unten, y nach links-unten
    def P(x, y, z):
        return (60 + (x - y) * u * 0.866, 30 + (x + y) * u * 0.5 - z)
    pts = lambda L: " ".join(f"{a:.1f},{b:.1f}" for a, b in L)
    X, Y = n, 1
    T = [P(0, 0, h), P(X, 0, h), P(X, Y, h), P(0, Y, h)]
    Lf = [P(0, Y, h), P(X, Y, h), P(X, Y, 0), P(0, Y, 0)]
    Rf = [P(X, 0, h), P(X, Y, h), P(X, Y, 0), P(X, 0, 0)]
    studs = ""
    for i in range(n):
        cx, cy = P(i + 0.5, 0.5, h)
        rx, ry = u * 0.36, u * 0.21
        studs += (f'<path d="M{cx-rx:.1f},{cy:.1f} v-7 a{rx:.1f},{ry:.1f} 0 0 1 {2*rx:.1f},0 v7 '
                  f'a{rx:.1f},{ry:.1f} 0 0 1 {-2*rx:.1f},0z" fill="{left}" stroke="#3a2a1a" stroke-width="1.2"/>'
                  f'<ellipse cx="{cx:.1f}" cy="{cy-7:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top}" stroke="#3a2a1a" stroke-width="1.2"/>')
    xs = [p[0] for p in T + Lf + Rf]
    ys = [p[1] for p in T + Lf + Rf]
    x0, x1, y0, y1 = min(xs) - 4, max(xs) + 4, min(ys) - 16, max(ys) + 4
    return (f'<svg viewBox="{x0:.0f} {y0:.0f} {x1-x0:.0f} {y1-y0:.0f}" style="height:{scale*(y1-y0):.0f}px">'
            f'<polygon points="{pts(Lf)}" fill="{left}" stroke="#3a2a1a" stroke-width="1.5"/>'
            f'<polygon points="{pts(Rf)}" fill="{right}" stroke="#3a2a1a" stroke-width="1.5"/>'
            f'<polygon points="{pts(T)}" fill="{top}" stroke="#3a2a1a" stroke-width="1.5"/>{studs}</svg>')

NAMES = {"r1": "Rot · einzeln", "b1": "Beige · einzeln", "r3": "Rot · 3er-Reihe", "b3": "Beige · 3er-Reihe"}

def day_counts(steps):
    r1 = sum(STEPS[s][0] for s in steps); b1 = sum(STEPS[s][1] for s in steps)
    r3 = sum(STEPS[s][2] for s in steps); b3 = sum(STEPS[s][3] for s in steps)
    return {"r1": r1, "b1": b1, "r3": r3, "b3": b3}

def parts_box(c, big=True):
    rows = ""
    for k in ("b1", "r1", "b3", "r3"):
        if c[k] == 0:
            continue
        rows += (f'<div class="part"><div class="pic">{brick_svg(k, 0.9 if big else 0.8)}</div>'
                 f'<div class="cnt">{c[k]}<span>x</span></div><div class="pname">{NAMES[k]}</div></div>')
    return rows

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Fredoka', 'DejaVu Sans', sans-serif; color: #2b1d12; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always;
        background: #FFF9EE; padding: 11mm 11mm 10mm; }
.frame { position:absolute; inset:5mm; border: 2.2mm solid #C8102E; border-radius: 7mm; pointer-events:none; }
.frame::after { content:''; position:absolute; inset:1.4mm; border: .6mm dashed #1F7A4D; border-radius: 5mm; }
h1,h2,h3 { margin: 0; font-weight: 700; }
.head { display:flex; align-items:center; gap: 6mm; margin: 2mm 3mm 4mm; }
.daynum { width: 34mm; height: 34mm; border-radius: 50%; background: #C8102E; color: #fff; display:flex;
          flex-direction:column; align-items:center; justify-content:center; box-shadow: 0 1.5mm 0 #7A0A1C; flex:none; }
.daynum small { font-size: 13pt; font-weight:500; letter-spacing:.5pt; margin-bottom:-2mm }
.daynum b { font-size: 46pt; line-height: 1; }
.head h2 { font-size: 22pt; color:#1F7A4D; }
.head p { margin: 1mm 0 0; font-size: 12.5pt; }
.body { display:flex; gap: 5mm; margin: 0 3mm; height: 222mm; }
.left > .box:last-child { margin-top:auto }
.left { width: 72mm; flex:none; display:flex; flex-direction:column; gap: 4mm; }
.box { background:#fff; border: .8mm solid #2b1d12; border-radius: 5mm; padding: 3.5mm 4mm; }
.box h3 { font-size: 14pt; color:#C8102E; margin-bottom: 2mm; }
.part { display:grid; grid-template-columns: 27mm 1fr; grid-template-rows: auto auto; align-items:center;
        border-bottom: .4mm dashed #e5d6b8; padding: 1mm 0; }
.part:last-child { border-bottom: none; }
.part .pic { grid-row: 1 / span 2; display:flex; justify-content:center; }
.cnt { font-size: 23pt; font-weight:700; line-height:1; }
.cnt span { font-size: 15pt; margin-left: 1mm; color:#7b6a55 }
.pname { font-size: 10pt; color:#5c4a36; }
.total { margin-top: 2mm; text-align:center; font-size: 11.5pt; background:#FDEBD3; border-radius: 3mm; padding: 1.5mm; }
ol.how { margin: 0; padding-left: 5.5mm; font-size: 11pt; line-height: 1.3; }
ol.how li { margin-bottom: 1.5mm; }
.tip { background:#E7F4EC; border-color:#1F7A4D; font-size: 11.5pt; line-height:1.35 }
.tip h3 { color:#1F7A4D }
.right { flex: 1; display:flex; gap: 3mm; justify-content:center; }
.plan { flex:1; background:#fff; border: .8mm solid #2b1d12; border-radius: 5mm; padding: 3mm; display:flex;
        flex-direction:column; align-items:center; min-width:0; }
.plan .lbl { font-size: 11pt; font-weight:700; color:#fff; background:#1F7A4D; border-radius: 3mm; padding: .8mm 3mm; margin-bottom: 2mm; }
.plan img { flex: 1; min-height:0; max-width:100%; object-fit: contain; border-radius: 2mm; }
.plan .up { font-size: 10pt; color:#5c4a36; margin-top: 1.5mm; text-align:center }
.foot { position:absolute; left: 14mm; right: 14mm; bottom: 10.5mm; display:flex; align-items:center; gap: 4mm; font-size: 11pt; }
.bar { flex:1; height: 5mm; background:#eadcc3; border-radius: 3mm; overflow:hidden; }
.bar i { display:block; height:100%; background: repeating-linear-gradient(45deg,#C8102E 0 3mm,#fff 3mm 5mm); }
.check { display:flex; align-items:center; gap: 2mm; font-weight:700; }
.check b { width: 7mm; height: 7mm; border: .7mm solid #2b1d12; border-radius: 1.5mm; background:#fff; display:inline-block }
/* Titel & Infoseiten */
.cover { display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; background: #C8102E; color:#fff; }
.cover .frame { border-color:#fff; } .cover .frame::after { border-color:#FFD66B; }
.cover h1 { font-size: 46pt; line-height:1.05; } .cover .sub { font-size: 18pt; margin-top: 6mm; }
.cover .snow { font-size: 40pt; letter-spacing: 6mm; margin: 8mm 0; }
.cover .bricks { display:flex; gap: 8mm; background:#FFF9EE; border-radius: 6mm; padding: 6mm 8mm; margin-top: 6mm; }
.cover .name { margin-top: 12mm; font-size: 16pt; border-bottom: .6mm solid #fff; padding: 0 30mm 1mm; }
.info h1 { font-size: 26pt; color:#C8102E; margin: 2mm 3mm 5mm; }
.grid2 { display:grid; grid-template-columns: 1fr 1fr; gap: 5mm; margin: 0 3mm; }
.info .box p { margin: 0 0 2mm; font-size: 12pt; line-height: 1.4; }
.info .big { display:flex; gap: 6mm; justify-content:space-around; align-items:flex-end; margin: 2mm 0 3mm; }
.info .big div { text-align:center; font-size: 11pt; }
table.pack { width: 100%; border-collapse: collapse; font-size: 10.5pt; }
table.pack th, table.pack td { border: .3mm solid #cdb994; padding: 1.15mm 2mm; text-align:center; }
table.pack th { background:#C8102E; color:#fff; }
table.pack tr:nth-child(even) td { background:#FBF1DF; }
table.pack td.d { font-weight:700; }
.hint { font-size: 10.5pt; color:#5c4a36; margin: 3mm 3mm 0; line-height:1.4 }
.sw { display:inline-block; vertical-align:middle }
"""

def page_day(d, steps, done_before, total_all):
    """Eine Seite pro Bauplan; Tage mit zwei Bauplänen bekommen zwei Seiten."""
    out = ""
    done = done_before
    for i, s in enumerate(steps):
        c = day_counts([s])
        n = sum(c.values())
        done += n
        pct = 100 * done / total_all
        multi = len(steps) > 1
        tag = f"Bild {'AB'[i]} · " if multi else ""
        if i == 0:
            title = "Los geht's!" if d == 1 else ("Das große Finale!" if d == 24 else "Heute baust du weiter!")
        else:
            title = f"Teil {'AB'[i]}: weiter geht's!"
        sub = f"Seite {i+1} von {len(steps)} · " if multi else ""
        tip = TIPS[d] if i == 0 else ("Jetzt kommt Bild B. Nimm die restlichen Teile aus dem Tütchen."
                                       + (" Danach ist dein Modell <b>fertig</b>!" if d == 24 else ""))
        hint = (f'<div class="total" style="background:#E7F4EC">Im Tütchen von Tag {d}: Teile für <b>beide</b> Seiten</div>'
                if multi and i == 0 else "")
        how = ("<li><b>Sortiere</b> die Teile nach Farbe und Form.</li>"
               "<li><b>Zähl nach</b>: Stimmt alles mit der Liste?</li>"
               "<li>Im Bild <b>ganz unten</b> anfangen. Die Linien zeigen, wo jeder Ring hinkommt.</li>"
               "<li>Grau = schon gebaut. Rot dort hin, wo es im Bild <b>rot</b> ist.</li>")
        out += f"""
<section class="page"><div class="frame"></div>
 <div class="head"><div class="daynum"><small>TAG</small><b>{d}</b></div>
  <div><h2>{title}</h2><p>{sub}{tag}Bauplan {s} · {n} Teile · ca. {max(15, round(n/7/5)*5)} Minuten</p></div></div>
 <div class="body">
  <div class="left">
   <div class="box"><h3>{'Das brauchst du heute' if not multi else 'Das brauchst du für Bild ' + 'AB'[i]}</h3>{parts_box(c)}<div class="total">Zusammen: <b>{n} Teile</b></div>{hint}</div>
   <div class="box tip"><h3>★ Tipp des Tages</h3>{tip}</div>
   {'<div class="box"><h3>So geht' + "'" + 's</h3><ol class="how">' + how + '</ol></div>' if i == 0 else ''}
  </div>
  <div class="right"><div class="plan"><div class="lbl">{tag}Bauplan {s}</div>
   <img src="bilder/schritt_{s:02d}.jpg"><div class="up">aus Heft {heft(s)} · Unten anfangen ⬆ nach oben bauen</div></div></div>
 </div>
 <div class="foot"><span>Fortschritt</span><div class="bar"><i style="width:{pct:.1f}%"></i></div>
  <span>{pct:.0f} %</span><span class="check"><b></b> Geschafft!</span></div>
</section>"""
    return out

def page_cover():
    return f"""
<section class="page cover"><div class="frame"></div>
 <div class="snow">✦ ❄ ✦</div>
 <h1>Mein Bau-<br>Adventskalender</h1>
 <div class="sub">24 Türchen · 24 Bautage · 1 Modell</div>
 <div class="bricks">{brick_svg('b1',1.5)}{brick_svg('r1',1.5)}{brick_svg('b3',1.5)}{brick_svg('r3',1.5)}</div>
 <div class="name">Dieser Kalender gehört:</div>
 <div class="snow">❄ ✦ ❄</div>
</section>"""

def page_howto():
    return f"""
<section class="page info"><div class="frame"></div>
 <h1>So funktioniert dein Kalender</h1>
 <div class="grid2">
  <div class="box"><h3>1. Die 4 Bausteine</h3>
   <div class="big"><div>{brick_svg('b1',1.3)}<br>Beige<br>einzeln</div><div>{brick_svg('r1',1.3)}<br>Rot<br>einzeln</div></div>
   <div class="big"><div>{brick_svg('b3',1.3)}<br>Beige<br>3er-Reihe</div><div>{brick_svg('r3',1.3)}<br>Rot<br>3er-Reihe</div></div>
   <p>Achtung: Die <b>3er-Reihe</b> sind drei Steine, die zusammenhängen. Nicht mit drei einzelnen verwechseln!</p></div>
  <div class="box"><h3>2. Jeden Tag ein Türchen</h3>
   <p>Hinter jedem Türchen ist ein Tütchen mit genau den Teilen für diesen Tag.</p>
   <p>Such die Seite mit der <b>gleichen Zahl</b> wie dein Türchen.</p>
   <p>Oben links steht, welche Teile du brauchst und wie viele. Zähl nach, bevor du anfängst!</p>
   <p>Nicht vorbauen! Sonst fehlen dir morgen Teile. 😉</p></div>
  <div class="box"><h3>3. So liest du die Bilder</h3>
   <p><b>⬆ Von unten nach oben:</b> Der unterste Ring im Bild kommt zuerst, dann der darüber, und so weiter.</p>
   <p><b>Linien</b> zeigen, wo der Ring genau aufgesetzt wird. Grüne Linien = großes Teil, rosa Linien = kleines Extra-Teil.</p>
   <p><b>Grau</b> = das hast du schon an den Tagen davor gebaut.</p>
   <p>Gibt es <b>zwei Säulen</b> nebeneinander, baust du erst die linke, dann die rechte.</p></div>
  <div class="box"><h3>4. Profi-Tricks</h3>
   <p>Die Steine haben an der Seite kleine <b>Rillen</b>. Damit kannst du sie seitlich zusammenstecken.</p>
   <p>Bau einen Ring erst lose zusammen und setz ihn dann als Ganzes auf.</p>
   <p>Fester drücken klappt am besten mit einem Lineal oder dem Daumen.</p>
   <p>Kleine Schälchen zum Sortieren helfen sehr!</p></div>
 </div>
 <div class="box tip" style="margin:5mm 3mm 0"><h3>⚠ Für Erwachsene</h3>
  Die Steine sind sehr klein (Mikro-Bausteine). Nicht für Kinder unter 3 Jahren, da kleine Teile verschluckt werden können.
  Jüngere Kinder brauchen beim Bauen Hilfe. Die Bilder stammen aus der Original-Anleitung (MPINPOP M7121) und wurden vergrößert und aufgehellt.
  Die Teile sind so auf 24 Tage verteilt, dass jeder Tag einen ganzen Bauabschnitt ergibt.</div>
</section>"""

def page_pack(total):
    rows = ""
    for d, steps in enumerate(DAYS, 1):
        c = day_counts(steps); n = sum(c.values())
        rows += (f"<tr><td class='d'>{d}</td><td>{' + '.join(map(str, steps))}</td><td>{c['b1']}</td><td>{c['r1']}</td>"
                 f"<td>{c['b3']}</td><td>{c['r3']}</td><td><b>{n}</b></td><td>☐</td></tr>")
        tot = None
    T = {k: sum(STEPS[s][i] for s in STEPS) for i, k in enumerate(("r1", "b1", "r3", "b3"))}
    rows += (f"<tr><td class='d'>Σ</td><td>1–26</td><td><b>{T['b1']}</b></td><td><b>{T['r1']}</b></td>"
             f"<td><b>{T['b3']}</b></td><td><b>{T['r3']}</b></td><td><b>{total}</b></td><td></td></tr>")
    sw = lambda k: f'<span class="sw">{brick_svg(k,0.6)}</span>'
    return f"""
<section class="page info"><div class="frame"></div>
 <h1>Packliste für die Tütchen (für Erwachsene)</h1>
 <div style="margin:0 3mm">
 <table class="pack"><tr><th>Tag /<br>Tür</th><th>Bauplan</th><th>{sw('b1')}<br>Beige einzeln</th><th>{sw('r1')}<br>Rot einzeln</th>
 <th>{sw('b3')}<br>Beige 3er</th><th>{sw('r3')}<br>Rot 3er</th><th>Summe</th><th>gepackt</th></tr>{rows}</table></div>
 <p class="hint">Tipp zum Packen: Erst alle Teile nach den 4 Sorten trennen. Dann für jeden Tag die Zahlen aus der Tabelle abzählen
 (z. B. mit einer Küchenwaage: 10 Steine wiegen und den Rest danach abwiegen). Jedes Tütchen mit der Tageszahl beschriften
 und diese Seite zurückbehalten. Die Zahlen stammen aus den Teilelisten der Original-Anleitung.
 Plane ein paar Ersatzteile ein: In der Packung liegen meist ein paar Steine extra.</p>
</section>"""

def page_end():
    return """
<section class="page cover"><div class="frame"></div>
 <div class="snow">★ ★ ★</div>
 <h1>Geschafft!<br>Frohe Weihnachten!</h1>
 <div class="sub">Du hast in 24 Tagen dein ganzes Modell gebaut.<br>Darauf kannst du richtig stolz sein!</div>
 <div style="margin-top:10mm;width:120mm;height:85mm;border:1mm dashed #fff;border-radius:6mm;display:flex;align-items:center;justify-content:center;font-size:15pt">Platz für ein Foto von deinem Modell</div>
 <div class="name">Fertig gebaut am: ____ . 12.</div>
</section>"""

def main():
    total = sum(sum(v) for v in STEPS.values())
    html = [f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Bau-Adventskalender</title>"
            "<link href='https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&display=swap' rel='stylesheet'>"
            f"<style>{CSS}</style></head><body>", page_cover(), page_howto()]
    done = 0
    for d, steps in enumerate(DAYS, 1):
        html.append(page_day(d, steps, done, total))
        done += sum(day_counts(steps).values())
    html += [page_end(), page_pack(total), "</body></html>"]
    (HERE / "kalender.html").write_text("\n".join(html), encoding="utf-8")
    print("Teile gesamt:", total)
    for d, steps in enumerate(DAYS, 1):
        print(d, steps, sum(day_counts(steps).values()))

if __name__ == "__main__":
    main()
