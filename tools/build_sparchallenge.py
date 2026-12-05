"""Erzeugt produkt/Sparchallenge_2027.xlsx – Produkt Nr. 3 (52-Wochen, 100 Umschläge, eigenes Sparziel)."""
import datetime as dt, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.chart import BarChart, Reference

JAHR = 2027; F = "Arial"; LILA = "6B4FBB"; HELL = "EEE9FA"; GELB = "FFF4CC"; GRUEN = "BFE3CF"
EUR = '#,##0.00 €;-#,##0.00 €;"-"'
thin = Side(style="thin", color="D0D0D0"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
CENTER = Alignment(horizontal="center", vertical="center")

def head(ws, row, values, col=1):
    for c, v in enumerate(values, start=col):
        x = ws.cell(row=row, column=c, value=v)
        x.font = Font(name=F, bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor=LILA)
        x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); x.border = BOX
def title(ws, t, s):
    ws["A1"] = t; ws["A1"].font = Font(name=F, size=18, bold=True, color=LILA)
    ws["A2"] = s; ws["A2"].font = Font(name=F, size=10, italic=True, color="666666")
def inp(c, fmt=None):
    c.fill = PatternFill("solid", fgColor=GELB); c.font = Font(name=F, color="0000FF"); c.border = BOX
    if fmt: c.number_format = fmt
def calc(c, fmt=None, bold=False):
    c.font = Font(name=F, bold=bold); c.border = BOX
    if fmt: c.number_format = fmt
def label(ws, ref, text):
    ws[ref] = text; ws[ref].font = Font(name=F, bold=True)
def bar(ws, rng):
    ws.conditional_formatting.add(rng, DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=LILA))

wb = Workbook()
# ---------------- Start ----------------
ws = wb.active; ws.title = "Start"
title(ws, f"Sparchallenge {JAHR}", "Spar dir dein Ziel zusammen – Schritt für Schritt, mit Häkchen und Fortschrittsbalken ✨")
for i, t in enumerate([
    "SO FUNKTIONIERT'S",
    "1. '52 Wochen': Jede Woche einen etwas höheren Betrag sparen. Mit 1 € Start sind es am Ende 1.378 €. Betrag gespart? → ✓ setzen.",
    "2. '100 Umschläge': 100 Felder von 1 bis 100. Such dir aus, welches Feld du heute sparst, und setz das ✓. Alle 100 = 5.050 €.",
    "    Zu viel? Stell oben den Faktor auf 0,5 (= 2.525 €) oder 0,2 (= 1.010 €).",
    "3. 'Mein Sparziel': Eigenes Ziel (Urlaub, Notgroschen, Auto …), Betrag und Datum eintragen. Du siehst sofort deine Rate pro Woche oder Monat.",
    "4. 'Übersicht': Alle Challenges auf einen Blick, mit Diagramm.",
    "",
    "LEGENDE",
    "Gelbe Felder mit blauer Schrift = hier etwas eintragen. Alles andere rechnet automatisch.",
    "Die Beispielwerte einfach überschreiben oder löschen.",
    "",
    "TIPP",
    "Richte dir ein eigenes Tagesgeld- oder Unterkonto ein und überweise den Betrag dort hin, sobald du das ✓ setzt.",
    "Teile deinen Fortschritt (z. B. als Screenshot). Das motiviert enorm!",
    "",
    "Funktioniert in Excel, Google Sheets (Datei > Importieren) und LibreOffice. Privater Gebrauch, keine Finanzberatung.",
], start=4):
    c = ws.cell(row=i, column=1, value=t)
    c.font = Font(name=F, bold=t.isupper() and t != "", size=11, color=LILA if t.isupper() else "222222")
ws.column_dimensions["A"].width = 125; ws.sheet_view.showGridLines = False

HAKEN = '"✓"'
# ---------------- 52 Wochen ----------------
w = wb.create_sheet("52 Wochen")
title(w, "52-Wochen-Challenge", "Woche für Woche ein bisschen mehr – Häkchen setzen, wenn gespart")
label(w, "A4", "Startbetrag (€)"); w["B4"] = 1; inp(w["B4"], EUR)
label(w, "A5", "Reihenfolge"); w["B5"] = "Aufsteigend"; inp(w["B5"])
dv = DataValidation(type="list", formula1='"Aufsteigend,Absteigend"'); w.add_data_validation(dv); dv.add("B5")
w["C5"] = "Absteigend = mit dem größten Betrag anfangen (leichter im Dezember!)"; w["C5"].font = Font(name=F, size=9, italic=True, color="666666")
R0, R1 = 12, 63
label(w, "A7", "Ziel"); w["B7"] = f"=SUM(C{R0}:C{R1})"; calc(w["B7"], EUR, True)
label(w, "A8", "Gespart"); w["B8"] = f'=SUMIF(D{R0}:D{R1},"✓",C{R0}:C{R1})'; calc(w["B8"], EUR, True)
label(w, "A9", "Fortschritt"); w["B9"] = "=IF(B7=0,0,B8/B7)"; calc(w["B9"], "0%", True); bar(w, "B9")
head(w, 11, ["Woche", f"Ab Montag", "Betrag (€)", "Gespart? ✓", "Summe gespart (€)"])
start = dt.date(JAHR, 1, 4)  # Montag der KW 1/2027
for i in range(52):
    r = R0 + i
    calc(w.cell(row=r, column=1, value=i + 1)); w.cell(row=r, column=1).alignment = CENTER
    calc(w.cell(row=r, column=2, value=start + dt.timedelta(weeks=i)), "DD.MM.YYYY")
    calc(w.cell(row=r, column=3, value=f'=$B$4*IF($B$5="Absteigend",53-A{r},A{r})'), EUR)
    c = w.cell(row=r, column=4, value="✓" if i < 3 else None); inp(c); c.alignment = CENTER
    calc(w.cell(row=r, column=5, value=f'=SUMIF($D${R0}:D{r},"✓",$C${R0}:C{r})'), EUR)
dv = DataValidation(type="list", formula1=HAKEN, allow_blank=True); w.add_data_validation(dv); dv.add(f"D{R0}:D{R1}")
w.conditional_formatting.add(f"A{R0}:E{R1}", FormulaRule(formula=[f'$D{R0}="✓"'], fill=PatternFill("solid", fgColor=GRUEN)))
for col, wd in zip("ABCDE", (16, 14, 13, 12, 18)): w.column_dimensions[col].width = wd
w.freeze_panes = f"A{R0}"

# ---------------- 100 Umschläge ----------------
u = wb.create_sheet("100 Umschläge")
title(u, "100-Umschläge-Challenge", "Such dir jeden Tag (oder jede Woche) ein Feld aus – Betrag sparen, ✓ daneben setzen")
label(u, "A4", "Faktor"); u["B4"] = 1; inp(u["B4"], "0.00")
u["C4"] = "1 = 1 € bis 100 € (gesamt 5.050 €) · 0,5 = 2.525 € · 0,2 = 1.010 € · 0,1 = 505 €"
u["C4"].font = Font(name=F, size=9, italic=True, color="666666")
label(u, "A6", "Ziel"); u["B6"] = "=5050*B4"; calc(u["B6"], EUR, True)
label(u, "A7", "Gespart"); calc(u["B7"], EUR, True)
label(u, "A8", "Fortschritt"); u["B8"] = "=IF(B6=0,0,B7/B6)"; calc(u["B8"], "0%", True); bar(u, "B8")
label(u, "A9", "Umschläge erledigt"); u["B9"] = '=COUNTIF(B12:U21,"✓")&" / 100"'; calc(u["B9"], None, True)
G0 = 12
parts = []
for row in range(10):
    r = G0 + row
    for k in range(10):
        n = row * 10 + k + 1; cn = 2 + 2 * k  # B, D, F … Betragsfeld; daneben Häkchen
        c = u.cell(row=r, column=cn, value=f"={n}*$B$4"); calc(c, '#,##0.## €', True); c.alignment = CENTER
        h = u.cell(row=r, column=cn + 1, value="✓" if n in (5, 12, 20, 37) else None); inp(h); h.alignment = CENTER
        L, H = c.column_letter, h.column_letter
        u.conditional_formatting.add(f"{L}{r}", FormulaRule(formula=[f'{H}{r}="✓"'], fill=PatternFill("solid", fgColor=GRUEN)))
    u.row_dimensions[r].height = 26
for k in range(10):
    parts.append(f'SUMIF({u.cell(row=G0, column=3+2*k).column_letter}{G0}:{u.cell(row=G0+9, column=3+2*k).column_letter}{G0+9},"✓",'
                 f'{u.cell(row=G0, column=2+2*k).column_letter}{G0}:{u.cell(row=G0+9, column=2+2*k).column_letter}{G0+9})')
u["B7"] = "=" + "+".join(parts)
dv = DataValidation(type="list", formula1=HAKEN, allow_blank=True); u.add_data_validation(dv)
for k in range(10):
    L = u.cell(row=G0, column=3 + 2 * k).column_letter; dv.add(f"{L}{G0}:{L}{G0+9}")
u.column_dimensions["A"].width = 18
for k in range(10):
    u.column_dimensions[u.cell(row=1, column=2 + 2 * k).column_letter].width = 9
    u.column_dimensions[u.cell(row=1, column=3 + 2 * k).column_letter].width = 4

# ---------------- Mein Sparziel ----------------
m = wb.create_sheet("Mein Sparziel")
title(m, "Mein Sparziel", "Ziel + Datum eintragen – die Tabelle sagt dir, wie viel du pro Woche oder Monat sparen musst")
rows = [("Wofür sparst du?", "Urlaub Italien 🌴", None), ("Zielbetrag (€)", 1500, EUR), ("Startdatum", dt.date(JAHR, 1, 1), "DD.MM.YYYY"),
        ("Zieldatum", dt.date(JAHR, 7, 1), "DD.MM.YYYY"), ("Sparrhythmus", "Monatlich", None)]
for i, (k, v, fmt) in enumerate(rows, start=4):
    label(m, f"A{i}", k); m[f"B{i}"] = v; inp(m[f"B{i}"], fmt)
dv = DataValidation(type="list", formula1='"Wöchentlich,Monatlich"'); m.add_data_validation(dv); dv.add("B8")
label(m, "A10", "Anzahl Raten")
m["B10"] = '=IF(B8="Wöchentlich",MAX(1,ROUNDUP((B7-B6)/7,0)),MAX(1,(YEAR(B7)-YEAR(B6))*12+MONTH(B7)-MONTH(B6)))'; calc(m["B10"], "0", True)
label(m, "A11", "Deine Rate"); m["B11"] = '=B5/B10'; calc(m["B11"], EUR, True); m["B11"].font = Font(name=F, bold=True, size=14, color=LILA)
m["C11"] = '=IF(B8="Wöchentlich","pro Woche","pro Monat")'; m["C11"].font = Font(name=F, italic=True, color="666666")
label(m, "A12", "Gespart"); m["B12"] = "=SUM(B17:B216)"; calc(m["B12"], EUR, True)
label(m, "A13", "Fehlt noch"); m["B13"] = "=MAX(0,B5-B12)"; calc(m["B13"], EUR, True)
label(m, "A14", "Fortschritt"); m["B14"] = "=IF(B5=0,0,MIN(1,B12/B5))"; calc(m["B14"], "0%", True); bar(m, "B14")
m["C14"] = '=IF(B12>=B5,"🎉 Ziel erreicht!",IF(TODAY()>B7,"Zieldatum vorbei – weiter so!",""))'; m["C14"].font = Font(name=F, bold=True, color=LILA)
head(m, 16, ["Datum", "Einzahlung (€)", "Notiz"])
bsp = [(dt.date(JAHR, 1, 31), 250, "Januar"), (dt.date(JAHR, 2, 28), 250, "Februar"), (dt.date(JAHR, 3, 15), 80, "Flohmarkt-Erlös 🙌")]
for i in range(200):
    r = 17 + i
    for c in (1, 2, 3): inp(m.cell(row=r, column=c))
    m.cell(row=r, column=1).number_format = "DD.MM.YYYY"; m.cell(row=r, column=2).number_format = EUR
for i, row in enumerate(bsp):
    for c, v in enumerate(row, start=1): m.cell(row=17 + i, column=c, value=v)
for col, wd in zip("ABC", (22, 20, 34)): m.column_dimensions[col].width = wd

# ---------------- Übersicht ----------------
o = wb.create_sheet("Übersicht")
title(o, f"Meine Sparchallenges {JAHR}", "Automatisch aus allen Blättern")
head(o, 4, ["Challenge", "Ziel (€)", "Gespart (€)", "Fehlt (€)", "Fortschritt"])
src = [("52 Wochen", "='52 Wochen'!B7", "='52 Wochen'!B8"), ("100 Umschläge", "='100 Umschläge'!B6", "='100 Umschläge'!B7"),
       ("=\"Sparziel: \"&'Mein Sparziel'!B4", "='Mein Sparziel'!B5", "='Mein Sparziel'!B12")]
for i, (n, z, g) in enumerate(src):
    r = 5 + i
    calc(o.cell(row=r, column=1, value=n), None, True)
    calc(o.cell(row=r, column=2, value=z), EUR); calc(o.cell(row=r, column=3, value=g), EUR)
    calc(o.cell(row=r, column=4, value=f"=MAX(0,B{r}-C{r})"), EUR)
    calc(o.cell(row=r, column=5, value=f"=IF(B{r}=0,0,MIN(1,C{r}/B{r}))"), "0%")
calc(o.cell(row=8, column=1, value="Gesamt"), None, True)
for col in "BCD": o[f"{col}8"] = f"=SUM({col}5:{col}7)"; calc(o[f"{col}8"], EUR, True)
o["E8"] = "=IF(B8=0,0,C8/B8)"; calc(o["E8"], "0%", True)
bar(o, "E5:E8")
for col, wd in zip("ABCDE", (34, 15, 15, 15, 14)): o.column_dimensions[col].width = wd
ch = BarChart(); ch.type = "bar"; ch.title = "Gespart vs. Ziel"; ch.height = 7; ch.width = 16
ch.add_data(Reference(o, min_col=2, max_col=3, min_row=4, max_row=7), titles_from_data=True)
ch.set_categories(Reference(o, min_col=1, min_row=5, max_row=7)); o.add_chart(ch, "A11")

for s in wb.worksheets: s.sheet_properties.tabColor = LILA
out = sys.argv[1] if len(sys.argv) > 1 else "produkt/Sparchallenge_2027.xlsx"
wb.save(out); print("gespeichert:", out)
