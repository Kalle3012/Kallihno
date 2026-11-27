"""Erzeugt die A5-Vorlage 'Unser erstes Jahr' (148 x 210 mm). Alle Maße in mm.
Aufruf: python3 make_template.py <ordner-mit-schriften>
Schriften: Great Vibes, Cormorant Garamond (Google Fonts, auch in Canva verfügbar)."""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color

FONTS = sys.argv[1] if len(sys.argv) > 1 else 'fonts'
pdfmetrics.registerFont(TTFont('Script', f'{FONTS}/GreatVibes-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CormI', f'{FONTS}/Cormorant-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CormSB', f'{FONTS}/Cormorant-SemiBold.ttf'))

W, H = 148, 210
c = canvas.Canvas('Unser_erstes_Jahr_A5.pdf', pagesize=(W * mm, H * mm))
c.setTitle('Unser erstes Jahr – A5 Bilderrahmen')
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


# Hintergrund
c.setFillColor(BG)
c.rect(0, 0, W * mm, H * mm, stroke=0, fill=1)

# Zierrahmen: doppelte feine Linie, Herzen in den Ecken
c.setStrokeColor(GOLD)
c.setLineWidth(0.6)
c.rect(4.5 * mm, 4.5 * mm, (W - 9) * mm, (H - 9) * mm)
c.setLineWidth(0.25)
c.rect(5.6 * mm, 5.6 * mm, (W - 11.2) * mm, (H - 11.2) * mm)
for x, t in [(5, 5), (W - 5, 5), (5, H - 5), (W - 5, H - 5)]:
    c.setFillColor(BG)
    c.circle(x * mm, Y(t), 1.8 * mm, stroke=0, fill=1)
    heart(x, t - 1.2, 2.6)

# Überschrift + Datum
c.setFillColor(ROSE)
c.setFont('Script', 31)
c.drawCentredString(cx * mm, Y(17.6), 'Unser erstes Jahr')
spaced('03.12.2025', cx - 14.5, 25.6, 'CormSB', 8.5, SOFT, 1.1)
spaced('03.12.2026', cx + 14.5, 25.6, 'CormSB', 8.5, SOFT, 1.1)
heart(cx, 23.3, 2.6)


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


slot(8, 28, 132, 45, 'Hauptfoto · 13,2 × 4,5 cm')

months = ['Dezember', 'Januar', 'Februar', 'März', 'April', 'Mai',
          'Juni', 'Juli', 'August', 'September', 'Oktober', 'November']
for i, m in enumerate(months):
    r, col = divmod(i, 4)
    x, top = 8 + col * 34, 78 + r * 37
    slot(x, top, 30, 30, '3 × 3 cm')
    spaced(m.upper(), x + 15, top + 34.3, 'CormSB', 6.8, TXT, 0.9)

# Widmung
c.setFillColor(TXT)
c.setFont('CormI', 12.5)
c.drawCentredString(cx * mm, Y(193.2), '365 Tage, unzählige Momente und jeder einzelne')
c.drawCentredString(cx * mm, Y(198.6), 'war schöner mit dir. Ich liebe dich.')
c.setStrokeColor(GOLD)
c.setLineWidth(0.4)
c.line((cx - 16) * mm, Y(202.4), (cx - 2.8) * mm, Y(202.4))
c.line((cx + 2.8) * mm, Y(202.4), (cx + 16) * mm, Y(202.4))
heart(cx, 201.1, 2.8, ROSE)
c.save()
