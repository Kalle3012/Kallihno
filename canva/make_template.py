"""Erzeugt die Bilderrahmen-Vorlage 'Unser erstes Jahr' als PDF. Alle Maße in mm.
Aufruf: python3 make_template.py <ordner-mit-schriften> [A5|A3|30x45]
Schriften: Great Vibes, Cormorant Garamond (Google Fonts, auch in Canva verfügbar)."""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color

FONTS = sys.argv[1] if len(sys.argv) > 1 else 'fonts'
FORMAT = (sys.argv[2] if len(sys.argv) > 2 else 'A5').upper()
COLLAGE = len(sys.argv) > 3 and sys.argv[3].lower() == 'collage'  # 3-4 Fotos pro Monat
# Jedes Format: Papier (mm), Layout-Einheiten W x H, Faktor K (Layout-Einheit -> mm)
# und die senkrechten Positionen in Layout-Einheiten.
A5_POS = dict(title=17.6, date=25.6, main=28, rows=(78, 115, 152), msg=(193.2, 198.6), div=202.4)
LAYOUTS = {
    'A5': dict(paper=(148, 210), W=148, H=210, K=1, pos=A5_POS),
    'A3': dict(paper=(297, 420), W=148, H=210, K=2, pos=A5_POS),
    # 30 x 45 cm: Fotos 6 x 6 cm / 26,4 x 9 cm, zusätzliche Höhe als Luft verteilt
    '30X45': dict(paper=(300, 450), W=150, H=225, K=2,
                  pos=dict(title=20.5, date=28.8, main=32, rows=(83, 122.5, 162),
                           msg=(206.5, 212.2), div=216.2)),
}
L = LAYOUTS[FORMAT]
P = L['pos']
pdfmetrics.registerFont(TTFont('Script', f'{FONTS}/GreatVibes-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CormI', f'{FONTS}/Cormorant-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CormSB', f'{FONTS}/Cormorant-SemiBold.ttf'))

W, H = L['W'], L['H']                # Layout-Einheiten
PW, PH = L['paper']                  # echtes Papier
K = L['K']                           # Skalierungsfaktor
OX = (PW - W * K) / 2                # horizontale Zentrierung
c = canvas.Canvas(f'Unser_erstes_Jahr_{FORMAT.lower() if FORMAT[0].isdigit() else FORMAT}{"_Monatscollage" if COLLAGE else ""}.pdf', pagesize=(PW * mm, PH * mm))
c.setTitle(f'Unser erstes Jahr – {FORMAT} Bilderrahmen'.replace('30X45', '30 x 45 cm'))
cx = W / 2


def Y(top):
    return (H - top) * mm


BG = HexColor('#F8F2EA')     # Hintergrund
ROSE = HexColor('#7A4A46')   # Überschrift
GOLD = HexColor('#B8976A')   # Linien, Herzen
TXT = HexColor('#4A3B36')
SOFT = HexColor('#9A8276')
SLOT = HexColor('#E7DCCF')
SLOTT = HexColor('#B3A091')


def heart(x, top, s, fill=GOLD):
    """Herz, horizontal zentriert bei x, Oberkante top, Breite s (mm)."""
    p = c.beginPath()
    X = lambda v: (x + v * s) * mm
    YY = lambda v: Y(top + v * s)
    p.moveTo(X(0), YY(0.25))
    p.curveTo(X(0), YY(0.0), X(-0.5), YY(-0.05), X(-0.5), YY(0.3))
    p.curveTo(X(-0.5), YY(0.55), X(-0.15), YY(0.7), X(0), YY(0.9))
    p.curveTo(X(0.15), YY(0.7), X(0.5), YY(0.55), X(0.5), YY(0.3))
    p.curveTo(X(0.5), YY(-0.05), X(0), YY(0.0), X(0), YY(0.25))
    p.close()
    c.setFillColor(fill)
    c.drawPath(p, stroke=0, fill=1)


def spaced(text, x, top, font, size, color, track):
    """Zentrierter Text mit Laufweite."""
    t = c.beginText()
    t.setFont(font, size)
    t.setCharSpace(track)
    t.setFillColor(color)
    w = pdfmetrics.stringWidth(text, font, size) + track * (len(text) - 1)
    t.setTextOrigin(x * mm - w / 2, Y(top))
    t.textOut(text)
    t.setCharSpace(0)  # Laufweite zurücksetzen (gilt sonst seitenweit)
    c.drawText(t)


# Hintergrund (ganzes Blatt), danach auf Zielformat skalieren
c.setFillColor(BG)
c.rect(0, 0, PW * mm, PH * mm, stroke=0, fill=1)
c.translate(OX * mm, 0)
c.scale(K, K)


def cm(v):
    """Layout-mm -> echte cm als Text, z. B. 30 -> '6' bei A3."""
    return f'{v * K / 10:.1f}'.rstrip('0').rstrip('.').replace('.', ',')

# ---------- Ranken & Blüten ----------
import math
LEAF = HexColor('#9FAA8A')
STEM = HexColor('#8C9879')
PETAL = HexColor('#D9AAA3')
PETAL2 = HexColor('#C48A83')


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    pt = [u**3*p0[i] + 3*u*u*t*p1[i] + 3*u*t*t*p2[i] + t**3*p3[i] for i in (0, 1)]
    d = [3*u*u*(p1[i]-p0[i]) + 6*u*t*(p2[i]-p1[i]) + 3*t*t*(p3[i]-p2[i]) for i in (0, 1)]
    return pt, math.atan2(d[1], d[0])


def leaf(x, y, ang, L, Wd, col=LEAF):
    c.saveState()
    c.translate(x, y)
    c.rotate(math.degrees(ang))
    p = c.beginPath()
    p.moveTo(0, 0)
    p.curveTo(L*0.3, -Wd, L*0.75, -Wd*0.8, L, 0)
    p.curveTo(L*0.75, Wd*0.8, L*0.3, Wd, 0, 0)
    p.close()
    c.setFillColor(col)
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(STEM); c.setLineWidth(0.08)
    c.line(0, 0, L*0.8, 0)  # Blattader
    c.restoreState()


def flower(x, y, r, petals=5, rot=0, col=PETAL, col2=PETAL2):
    for k in range(petals):
        a = math.radians(rot + k*360/petals)
        c.saveState()
        c.translate(x, y)
        c.rotate(math.degrees(a))
        c.setFillColor(col2)
        c.ellipse(-r*0.42, 0, r*0.42, r*1.05, stroke=0, fill=1)
        c.setFillColor(col)
        c.ellipse(-r*0.33, r*0.08, r*0.33, r*0.95, stroke=0, fill=1)
        c.restoreState()
    c.setFillColor(GOLD)
    c.circle(x, y, r*0.28, stroke=0, fill=1)
    c.setFillColor(HexColor('#E8D3A9'))
    c.circle(x - r*0.07, y + r*0.07, r*0.1, stroke=0, fill=1)


def bud(x, y, ang, r):
    c.saveState(); c.translate(x, y); c.rotate(math.degrees(ang))
    c.setFillColor(PETAL2); c.ellipse(0, -r*0.55, r*1.6, r*0.55, stroke=0, fill=1)
    c.setFillColor(LEAF)
    p = c.beginPath(); p.moveTo(-0.2, 0); p.curveTo(r*0.5, -r*0.8, r*0.8, -r*0.4, r*0.9, 0)
    p.curveTo(r*0.8, r*0.4, r*0.5, r*0.8, -0.2, 0); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def vine(p0, p1, p2, p3, leaves, Ls=2.3, Ws=0.9, end='bud'):
    """Ranke als Bezierkurve in lokalen mm-Koordinaten, Blätter abwechselnd links/rechts."""
    c.setStrokeColor(STEM); c.setLineWidth(0.22); c.setLineCap(1)
    p = c.beginPath(); p.moveTo(*p0); p.curveTo(*p1, *p2, *p3); c.drawPath(p, stroke=1, fill=0)
    for i, t in enumerate(leaves):
        (x, y), a = bez(p0, p1, p2, p3, t)
        side = 1 if i % 2 == 0 else -1
        k = 1 - 0.35*t
        leaf(x, y, a + side*math.radians(42), Ls*k, Ws*k)
    (x, y), a = bez(p0, p1, p2, p3, 1)
    if end == 'bud':
        bud(x, y, a, 0.9)
    elif end == 'berry':
        c.setFillColor(PETAL2); c.circle(x, y, 0.45, stroke=0, fill=1)


def corner_spray(px, py, sx, sy, k=1.25):
    """Blütenranke in einer Ecke. px/py = Eckpunkt (mm, von oben links), sx/sy = Spiegelung."""
    c.saveState()
    c.translate(px*mm, Y(py))
    c.scale(sx*mm*k, -sy*mm*k)  # lokale Einheit = k mm, y nach unten (bzw. gespiegelt)
    c.setFillColor(BG); c.circle(0, 0, 3.6, stroke=0, fill=1)
    # Ranke entlang der oberen Kante
    vine((0.5, 0.6), (8, 3.6), (16, -1.6), (27, 1.4), [0.12, 0.24, 0.36, 0.5, 0.63, 0.77, 0.9])
    # Ranke entlang der seitlichen Kante
    vine((0.6, 0.5), (3.4, 5.5), (-1.2, 10), (1.3, 16.5), [0.15, 0.32, 0.5, 0.68, 0.85], Ls=2.1, Ws=0.85)
    # Nebenblüte + Hauptblüte
    flower(11.5, 2.15, 1.25, rot=15)
    flower(1.6, 9.2, 1.0, rot=40)
    leaf(1.2, 1.2, math.radians(45), 4.2, 1.5)
    leaf(1.2, 1.2, math.radians(10), 3.4, 1.2, col=HexColor('#B3BC9F'))
    leaf(1.2, 1.2, math.radians(80), 3.4, 1.2, col=HexColor('#B3BC9F'))
    flower(0.9, 0.9, 2.3, rot=8)
    c.restoreState()


def mini_vine(px, py, sx):
    """Kleine waagrechte Ranke für den Trenner unter der Widmung."""
    c.saveState()
    c.translate(px*mm, Y(py))
    c.scale(sx*mm, -mm)
    vine((0, 0), (4, -1.2), (9, 1.0), (15, -0.2), [0.2, 0.4, 0.6, 0.8], Ls=1.8, Ws=0.7, end='berry')
    c.restoreState()


# Zierrahmen: doppelte feine Linie, Blütenranken in den Ecken
c.setStrokeColor(GOLD)
c.setLineWidth(0.6)
c.rect(4.5 * mm, 4.5 * mm, (W - 9) * mm, (H - 9) * mm)
c.setLineWidth(0.25)
c.rect(5.6 * mm, 5.6 * mm, (W - 11.2) * mm, (H - 11.2) * mm)
for x, t, sx, sy in [(5, 5, 1, 1), (W - 5, 5, -1, 1), (5, H - 5, 1, -1), (W - 5, H - 5, -1, -1)]:
    corner_spray(x, t, sx, sy)

# Überschrift + Datum
c.setFillColor(ROSE)
c.setFont('Script', 31)
c.drawCentredString(cx * mm, Y(P['title']), 'Unser erstes Jahr')
spaced('03.12.2025', cx - 14.5, P['date'], 'CormSB', 8.5, SOFT, 1.1)
spaced('03.12.2026', cx + 14.5, P['date'], 'CormSB', 8.5, SOFT, 1.1)
heart(cx, P['date'] - 2.3, 2.6)


def slot(x, top, w, h, label):
    """Fotofeld w x h (mm) mit weißem Fotorand + weichem Schatten außerhalb der Fläche."""
    c.setFillColor(Color(0.35, 0.25, 0.2, alpha=0.10))
    c.rect((x - 0.5) * mm, Y(top + h + 1.3), (w + 1.5) * mm, (h + 1.5) * mm, stroke=0, fill=1)
    c.setFillColor(HexColor('#FFFFFF'))
    c.rect((x - 0.8) * mm, Y(top + h + 0.8), (w + 1.6) * mm, (h + 1.6) * mm, stroke=0, fill=1)
    c.setFillColor(SLOT)
    c.rect(x * mm, Y(top + h), w * mm, h * mm, stroke=0, fill=1)
    c.setFillColor(SLOTT)
    c.setFont('CormI', 9)
    c.drawCentredString((x + w / 2) * mm, Y(top + h / 2 + 1), label)


X0 = (W - 132) / 2
slot(X0, P['main'], 132, 45, f'Hauptfoto · {cm(132)} × {cm(45)} cm')

months = ['Dezember', 'Januar', 'Februar', 'März', 'April', 'Mai',
          'Juni', 'Juli', 'August', 'September', 'Oktober', 'November']
# Monats-Collagen: 4 Aufteilungen im 30er-Quadrat (Layout-Einheiten), Steg G
G = 0.75
h2 = (30 - G) / 2            # halbe Kante
t3 = (30 - 2 * G) / 3        # Drittel
COLLAGES = [
    # A: 4 gleich große Quadrate
    [(0, 0, h2, h2), (h2 + G, 0, h2, h2), (0, h2 + G, h2, h2), (h2 + G, h2 + G, h2, h2)],
    # B: großes Hochformat links, 2 kleine rechts
    [(0, 0, 2 * t3 + G, 30), (2 * t3 + 2 * G, 0, t3, h2), (2 * t3 + 2 * G, h2 + G, t3, h2)],
    # C: Querformat oben, 2 Quadrate unten
    [(0, 0, 30, h2), (0, h2 + G, h2, h2), (h2 + G, h2 + G, h2, h2)],
    # D: großes Querformat oben, 3 kleine unten
    [(0, 0, 30, 2 * t3 + G), (0, 2 * t3 + 2 * G, t3, t3), (t3 + G, 2 * t3 + 2 * G, t3, t3),
     (2 * (t3 + G), 2 * t3 + 2 * G, t3, t3)],
]


def collage_slot(x, top, parts):
    c.setFillColor(Color(0.35, 0.25, 0.2, alpha=0.10))
    c.rect((x - 0.5) * mm, Y(top + 31.3), 31.5 * mm, 31.5 * mm, stroke=0, fill=1)
    c.setFillColor(HexColor('#FFFFFF'))
    c.rect((x - 0.8) * mm, Y(top + 30.8), 31.6 * mm, 31.6 * mm, stroke=0, fill=1)
    for n, (dx, dy, w, h) in enumerate(parts, 1):
        c.setFillColor(SLOT)
        c.rect((x + dx) * mm, Y(top + dy + h), w * mm, h * mm, stroke=0, fill=1)
        c.setFillColor(SLOTT)
        c.setFont('CormI', 5.2)
        c.drawCentredString((x + dx + w / 2) * mm, Y(top + dy + h / 2 + 0.2), f'{cm(w)} × {cm(h)}')


for i, m in enumerate(months):
    r, col = divmod(i, 4)
    x, top = X0 + col * 34, P['rows'][r]
    if COLLAGE:
        collage_slot(x, top, COLLAGES[i % 4])
    else:
        slot(x, top, 30, 30, f'{cm(30)} × {cm(30)} cm')
    spaced(m.upper(), x + 15, top + 34.3, 'CormSB', 6.8, TXT, 0.9)

# Widmung
c.setFillColor(TXT)
c.setFont('CormI', 12.5)
c.drawCentredString(cx * mm, Y(P['msg'][0]), '365 Tage, unzählige Momente und jeder einzelne')
c.drawCentredString(cx * mm, Y(P['msg'][1]), 'war schöner mit dir. Ich liebe dich.')
mini_vine(cx - 2.6, P['div'], -1)
mini_vine(cx + 2.6, P['div'], 1)
heart(cx, P['div'] - 1.3, 2.8, ROSE)
c.save()
