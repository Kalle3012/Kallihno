from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
pdfmetrics.registerFont(TTFont('Serif','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'))
pdfmetrics.registerFont(TTFont('SerifI','/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'))
W,H=148,210
c=canvas.Canvas('Unser_erstes_Jahr_A5.pdf',pagesize=(W*mm,H*mm))
c.setTitle('Unser erstes Jahr – A5 Bilderrahmen')
def Y(top): return (H-top)*mm
bg=HexColor('#FAF6F0'); ink=HexColor('#3B2F2F'); soft=HexColor('#8A7A6E'); slot=HexColor('#E9E1D6'); slotT=HexColor('#A89888')
c.setFillColor(bg); c.rect(0,0,W*mm,H*mm,stroke=0,fill=1)
cx=W/2*mm
c.setFillColor(ink); c.setFont('Serif',26); c.drawCentredString(cx,Y(19),'Unser erstes Jahr')
c.setFillColor(soft); c.setFont('Serif',10); c.drawCentredString(cx,Y(25),'03.12.2025 – 03.12.2026')
def box(x,top,w,h,label):
    c.setFillColor(slot); c.rect(x*mm,Y(top+h),w*mm,h*mm,stroke=0,fill=1)
    c.setFillColor(slotT); c.setFont('Serif',8); c.drawCentredString((x+w/2)*mm,Y(top+h/2+1),label)
box(8,28,132,45,'Hauptfoto 13,2 × 4,5 cm')
months=['Dez','Jan','Feb','Mär','Apr','Mai','Jun','Jul','Aug','Sep','Okt','Nov']
for i,m in enumerate(months):
    r,col=divmod(i,4); x=8+col*34; top=78+r*37
    box(x,top,30,30,'3 × 3 cm')
    c.setFillColor(ink); c.setFont('Serif',9); c.drawCentredString((x+15)*mm,Y(top+34),m)
c.setFillColor(ink); c.setFont('SerifI',11)
c.drawCentredString(cx,Y(194),'365 Tage, unzählige Momente und jeder einzelne')
c.drawCentredString(cx,Y(199.5),'war schöner mit dir. Ich liebe dich.')
c.save()
