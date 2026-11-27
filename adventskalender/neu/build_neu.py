#!/usr/bin/env python3
"""Neue 24-Tage-Anleitung für den Bausatz M7121 (Bär, 4.914 Teile).

Grundlage: die 98 Bauschritte der digitalen Original-Anleitung (Viewer).
- Schritte 1–28: komplett neu berechnet (eigenes 3D-Modell, eigene Draufsicht-Pläne)
- Schritte 29–98: saubere Bilder aus der digitalen Anleitung, neu zugeschnitten
- Teile pro Schritt: aus den Teilelisten des Viewers (Summe = 4.914 wie auf der Packung)
Aufruf: python3 build_neu.py  (danach node ../render_pdf.js-Variante unten)
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from build_kalender import brick_svg, CSS as BASE_CSS  # gleiche Steinsymbole & Grundstil

LEG = {int(k): v for k, v in json.loads((HERE / "teile_pro_schritt.json").read_text()).items()}
KEYS = ("t1", "r1", "t3", "r3")
NAMES = {"t1": "Beige · einzeln", "r1": "Rot · einzeln", "t3": "Beige · 3er-Reihe", "r3": "Rot · 3er-Reihe"}
ICON = {"t1": "b1", "r1": "r1", "t3": "b3", "r3": "r3"}
N_STEPS = 98

def n(s): return sum(LEG[s][k] for k in KEYS)

def split_days(days=24):
    """Schritte zusammenhängend auf 24 Tage verteilen, so gleichmäßig wie möglich (min. Summe der Abweichungsquadrate)."""
    w = [n(s) for s in range(1, N_STEPS + 1)]
    tgt = sum(w) / days
    pre = [0]
    for x in w: pre.append(pre[-1] + x)
    INF = float("inf")
    dp = [[INF] * (N_STEPS + 1) for _ in range(days + 1)]
    cut = [[0] * (N_STEPS + 1) for _ in range(days + 1)]
    dp[0][0] = 0
    for d in range(1, days + 1):
        for i in range(d, N_STEPS + 1):
            for j in range(d - 1, i):
                v = dp[d - 1][j] + (pre[i] - pre[j] - tgt) ** 2
                if v < dp[d][i]: dp[d][i], cut[d][i] = v, j
    res, i = [], N_STEPS
    for d in range(days, 0, -1):
        j = cut[d][i]; res.append(list(range(j + 1, i + 1))); i = j
    return res[::-1]

DAYS = split_days()

def img_for(s):
    if s <= 28: return [("", f"bilder/s{s:02d}.png")]
    if s == 98: return []
    out = [("Bär", f"bilder/s{s:02d}.jpg")]
    if (HERE / f"bilder/s{s:02d}_lade.jpg").exists():
        out.append(("Schublade", f"bilder/s{s:02d}_lade.jpg"))
    return out

def parts_row(c, scale=0.55):
    return "".join(f'<span class="pp">{brick_svg(ICON[k], scale)}<b>{c[k]}x</b></span>' for k in KEYS if c[k])

def step_box(s):
    imgs = img_for(s)
    if imgs:
        pics = "".join(f'<figure><img src="{p}">{f"<figcaption>{t}</figcaption>" if t and len(imgs) > 1 else ""}</figure>' for t, p in imgs)
    else:
        pics = ('<div class="missing">Letzter Schritt: die letzten kleinen Steine oben auf den Kopf setzen. '
                'Schau dazu auf das Bild „Finished!“ im Papierheft.</div>')
    hint = ("Neue Steine = <b>beige/rot</b>. Grau = schon gebaut." if s <= 28
            else "Neue Steine = <b>beige/rot</b>. Türkis = schon gebaut.")
    return f"""<div class="step"><div class="sh"><span class="sn">{s}</span><div class="sp">{parts_row(LEG[s])}</div></div>
      <div class="pics">{pics}</div><div class="sf">{hint}</div></div>"""

CSS = BASE_CSS + """
.dayhead { display:flex; align-items:center; gap:5mm; margin: 1mm 3mm 3mm; }
.dayhead h2 { font-size: 20pt; color:#1F7A4D; }
.dayhead p { margin: .5mm 0 0; font-size: 11pt; }
.need { display:flex; gap: 4mm; background:#fff; border:.7mm solid #2b1d12; border-radius:4mm; padding: 2mm 4mm; margin: 0 3mm 3mm; align-items:center; }
.need h3 { font-size: 12.5pt; color:#C8102E; margin-right: 2mm; }
.need .it { display:flex; flex-direction:column; align-items:center; font-size: 9pt; color:#5c4a36 }
.need .it b { font-size: 17pt; color:#2b1d12 }
.steps { display:flex; gap: 4mm; margin: 0 3mm; }
.step { flex:1; min-width:0; background:#fff; border:.7mm solid #2b1d12; border-radius:4mm; padding: 2.5mm; display:flex; flex-direction:column; }
.sh { display:flex; align-items:center; gap: 3mm; border-bottom:.4mm dashed #e5d6b8; padding-bottom: 2mm; }
.sn { background:#1F7A4D; color:#fff; font-weight:700; font-size: 20pt; min-width: 13mm; height: 13mm; border-radius: 3mm; display:flex; align-items:center; justify-content:center; padding: 0 2mm }
.sp { display:flex; flex-wrap:wrap; gap: 1mm 3mm; }
.pp { display:inline-flex; align-items:center; gap: 1mm; font-size: 12pt; }
.pp svg { height: 7mm !important; width:auto }
.pics { flex:1; display:flex; flex-direction:column; gap:2mm; min-height:0; padding-top: 2mm }
.pics figure { margin:0; flex:1; min-height:0; width:100%; display:flex; flex-direction:column; align-items:center }
.pics img { width:100%; flex:1; min-height:0; object-fit:contain; display:block }
.iso .pics img { height:100% }
.pics figcaption { font-size: 10pt; font-weight:700; color:#C8102E }
.sf { font-size: 9.5pt; color:#5c4a36; text-align:center; margin-top: 1mm }
.missing { font-size: 12pt; padding: 6mm; text-align:center; background:#FDEBD3; border-radius:3mm }
.iso { text-align:center } .iso img { max-height: 100%; max-width: 100% }
"""

def pages_for_day(d, steps, done_before, total):
    c = {k: sum(LEG[s][k] for s in steps) for k in KEYS}
    tot = sum(c.values())
    need = "".join(f'<div class="it">{brick_svg(ICON[k], 0.75)}<b>{c[k]}x</b>{NAMES[k]}</div>' for k in KEYS if c[k])
    chunks = [steps[i:i + 2] for i in range(0, len(steps), 2)]
    pages = []
    done = done_before
    for pi, ch in enumerate(chunks):
        done += sum(n(s) for s in ch)
        pct = 100 * done / total
        head = ""
        if pi == 0:
            title = "Los geht's!" if d == 1 else ("Das große Finale!" if d == 24 else "Heute baust du weiter!")
            head = (f'<div class="dayhead"><div class="daynum"><small>TAG</small><b>{d}</b></div><div><h2>{title}</h2>'
                    f'<p>Bauschritte {steps[0]}–{steps[-1]} · {tot} Teile · {len(steps)} Schritte</p></div></div>'
                    f'<div class="need"><h3>Das brauchst du heute:</h3>{need}</div>')
            h = 192
        else:
            head = f'<div class="dayhead"><div class="daynum" style="width:20mm;height:20mm"><b style="font-size:26pt">{d}</b></div><div><h2>Tag {d} · weiter geht\'s</h2></div></div>'
            h = 226
        boxes = "".join(step_box(s) for s in ch)
        if len(ch) == 1 and steps[-1] <= 28 and pi == len(chunks) - 1:
            boxes += f'<div class="step iso"><div class="sh"><span class="sn">★</span><b>So sieht es jetzt aus</b></div><div class="pics"><img src="bilder/iso_{min(28, (steps[-1] // 4) * 4):02d}.png"></div></div>'
        pages.append(f"""<section class="page"><div class="frame"></div>{head}
          <div class="steps" style="height:{h}mm">{boxes}</div>
          <div class="foot"><span>Fortschritt</span><div class="bar"><i style="width:{pct:.1f}%"></i></div><span>{pct:.0f} %</span>
          <span class="check"><b></b> Geschafft!</span></div></section>""")
    return pages

def cover():
    b = "".join(brick_svg(k, 1.5) for k in ("b1", "r1", "b3", "r3"))
    return f"""<section class="page cover"><div class="frame"></div><div class="snow">✦ ❄ ✦</div>
     <h1>Mein Bären-<br>Adventskalender</h1><div class="sub">24 Türchen · 98 Bauschritte · 4.914 Steine</div>
     <div class="bricks">{b}</div><div class="name">Dieser Kalender gehört:</div><div class="snow">❄ ✦ ❄</div></section>"""

def howto():
    return f"""<section class="page info"><div class="frame"></div><h1>So funktioniert dein Kalender</h1><div class="grid2">
     <div class="box"><h3>1. Die 4 Bausteine</h3>
      <div class="big"><div>{brick_svg('b1',1.3)}<br>Beige einzeln</div><div>{brick_svg('r1',1.3)}<br>Rot einzeln</div></div>
      <div class="big"><div>{brick_svg('b3',1.3)}<br>Beige 3er-Reihe</div><div>{brick_svg('r3',1.3)}<br>Rot 3er-Reihe</div></div>
      <p>Die <b>3er-Reihe</b> sind drei Steine, die fest zusammenhängen.</p></div>
     <div class="box"><h3>2. Jeden Tag ein Türchen</h3>
      <p>Im Tütchen sind genau die Teile für diesen Tag. Oben auf der Seite steht, wie viele es sind.</p>
      <p><b>Zähl nach</b>, bevor du anfängst, und bau die Schritte in der richtigen Reihenfolge (grüne Nummern).</p></div>
     <div class="box"><h3>3. So liest du die Bilder</h3>
      <p>Du schaust <b>von oben</b> auf dein Modell. Jedes Bild ist <b>eine neue Lage</b> Steine.</p>
      <p><b>Beige und Rot</b> = die neuen Steine von heute. <b>Grau oder Türkis</b> = das hast du schon gebaut.</p>
      <p>Ab Schritt 30 baust du nebenbei die <b>Schublade</b> – dafür gibt es ein zweites Bild.</p></div>
     <div class="box"><h3>4. Profi-Tricks</h3>
      <p>Sortiere die Teile vorher in Schälchen nach Farbe und Form.</p>
      <p>Zähl an den Noppen ab, wo ein Stein hinkommt – am besten von einer Ecke aus.</p>
      <p>Die Steine haben seitliche Rillen: so kann man sie auch nebeneinander stecken.</p></div></div>
     <div class="box tip" style="margin:5mm 3mm 0"><h3>⚠ Für Erwachsene</h3>Mini-Bausteine – nicht für Kinder unter 3 Jahren.
      Teile pro Tag stammen aus den Teilelisten der digitalen Original-Anleitung M7121 (Summe 4.914 = Packung).</div></section>"""

def packlist():
    rows = ""
    for d, st in enumerate(DAYS, 1):
        c = {k: sum(LEG[s][k] for s in st) for k in KEYS}
        rows += f"<tr><td class='d'>{d}</td><td>{st[0]}–{st[-1]}</td>" + "".join(f"<td>{c[k]}</td>" for k in KEYS) + f"<td><b>{sum(c.values())}</b></td><td>☐</td></tr>"
    T = {k: sum(LEG[s][k] for s in LEG) for k in KEYS}
    rows += "<tr><td class='d'>Σ</td><td>1–98</td>" + "".join(f"<td><b>{T[k]}</b></td>" for k in KEYS) + f"<td><b>{sum(T.values())}</b></td><td></td></tr>"
    sw = lambda k: f'<span class="sw">{brick_svg(ICON[k], 0.6)}</span>'
    return f"""<section class="page info"><div class="frame"></div><h1>Packliste für die Tütchen</h1><div style="margin:0 3mm">
     <table class="pack"><tr><th>Tag</th><th>Schritte</th>{''.join(f'<th>{sw(k)}<br>{NAMES[k]}</th>' for k in KEYS)}<th>Summe</th><th>gepackt</th></tr>{rows}</table></div>
     <p class="hint">Erst alle Steine nach den 4 Sorten trennen, dann pro Tag abzählen (Tipp: 10 Steine wiegen, Rest mit der Küchenwaage abwiegen).
     Tütchen mit der Tageszahl beschriften. In der Packung liegen meist ein paar Ersatzsteine extra.</p></section>"""

def end():
    return """<section class="page cover"><div class="frame"></div><div class="snow">★ ★ ★</div><h1>Geschafft!<br>Frohe Weihnachten!</h1>
     <div class="sub">Dein Bär ist fertig – schieb jetzt noch die rote Schublade in den Bauch!</div>
     <div style="margin-top:10mm;width:120mm;height:85mm;border:1mm dashed #fff;border-radius:6mm;display:flex;align-items:center;justify-content:center;font-size:15pt">Platz für ein Foto von deinem Bären</div>
     <div class="name">Fertig gebaut am: ____ . 12.</div></section>"""

def main():
    total = sum(n(s) for s in LEG)
    html = ["<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Bären-Adventskalender</title>",
            "<link href='https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&display=swap' rel='stylesheet'>",
            f"<style>{CSS}</style></head><body>", cover(), howto()]
    done = 0
    for d, st in enumerate(DAYS, 1):
        html += pages_for_day(d, st, done, total)
        done += sum(n(s) for s in st)
    html += [end(), packlist(), "</body></html>"]
    (HERE / "kalender_neu.html").write_text("\n".join(html), encoding="utf-8")
    print("Teile gesamt:", total)
    for d, st in enumerate(DAYS, 1): print(f"Tag {d:2d}: Schritte {st[0]:2d}-{st[-1]:2d}  {sum(n(s) for s in st)} Teile")

if __name__ == "__main__":
    main()
