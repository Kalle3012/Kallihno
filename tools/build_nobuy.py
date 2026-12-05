"""Erzeugt produkt/No-Buy-Jahr_2027.xlsx – Produkt Nr. 4 (No-Buy / Low-Buy Year Tracker)."""
import datetime as dt, calendar, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.chart import BarChart, Reference

JAHR = 2027; F = "Arial"; PETROL = "1F6F78"; GELB = "FFF4CC"; GRUEN = "BFE3CF"; GRAU = "EEEEEE"
EUR = '#,##0.00 €;-#,##0.00 €;"-"'
thin = Side(style="thin", color="D0D0D0"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
CENTER = Alignment(horizontal="center", vertical="center")
MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]

def head(ws, row, values, col=1):
    for c, v in enumerate(values, start=col):
        x = ws.cell(row=row, column=c, value=v)
        x.font = Font(name=F, bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor=PETROL)
        x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); x.border = BOX
def title(ws, t, s):
    ws["A1"] = t; ws["A1"].font = Font(name=F, size=18, bold=True, color=PETROL)
    ws["A2"] = s; ws["A2"].font = Font(name=F, size=10, italic=True, color="666666")
def inp(c, fmt=None):
    c.fill = PatternFill("solid", fgColor=GELB); c.font = Font(name=F, color="0000FF"); c.border = BOX
    if fmt: c.number_format = fmt
def calc(c, fmt=None, bold=False):
    c.font = Font(name=F, bold=bold); c.border = BOX
    if fmt: c.number_format = fmt

wb = Workbook()
# ---------------- Start ----------------
ws = wb.active; ws.title = "Start"
title(ws, f"Mein No-Buy-Jahr {JAHR}", "Weniger kaufen, mehr sparen – und sehen, wie viel es wirklich bringt 🌱")
for i, t in enumerate([
    "SO FUNKTIONIERT'S",
    "1. 'Meine Regeln': Was kaufst du dieses Jahr nicht? Was bleibt erlaubt? Und WARUM machst du das? (Hilft in schwachen Momenten!)",
    "2. 'No-Spend-Kalender': Jeden Tag ohne unnötige Ausgabe ein ✓ setzen. Ein ✗ markiert Tage, an denen du etwas gekauft hast.",
    "3. 'Nicht gekauft': Jedes Mal, wenn du etwas NICHT kaufst, trag es mit Preis ein. So siehst du, wie viel du gespart hast.",
    "4. 'Wunschliste': Die 30-Tage-Regel. Statt sofort zu kaufen, kommt es auf die Liste. Willst du es nach 30 Tagen noch?",
    "5. 'Übersicht': No-Spend-Tage und gespartes Geld pro Monat, mit Diagramm.",
    "",
    "NO-BUY ODER LOW-BUY?",
    "No-Buy = gar nichts Unnötiges kaufen. Low-Buy = weniger und bewusster kaufen (z. B. nur 12 neue Teile im Jahr).",
    "Beides funktioniert mit dieser Vorlage. Tipp für Anfänger: Starte mit Low-Buy.",
    "",
    "LEGENDE",
    "Gelbe Felder mit blauer Schrift = hier etwas eintragen. Alles andere rechnet automatisch.",
    "Die Beispielwerte einfach überschreiben oder löschen.",
    "",
    "Funktioniert in Excel, Google Sheets (Datei > Importieren) und LibreOffice. Privater Gebrauch, keine Finanzberatung.",
], start=4):
    c = ws.cell(row=i, column=1, value=t)
    c.font = Font(name=F, bold=t.isupper() and t != "", size=11, color=PETROL if t.isupper() else "222222")
ws.column_dimensions["A"].width = 125; ws.sheet_view.showGridLines = False

# ---------------- Meine Regeln ----------------
r = wb.create_sheet("Meine Regeln")
title(r, "Meine Regeln", "Schreib sie auf – dann gelten sie auch")
r["A4"] = "Mein Modus"; r["A4"].font = Font(name=F, bold=True); r["B4"] = "Low-Buy"; inp(r["B4"])
dv = DataValidation(type="list", formula1='"No-Buy,Low-Buy"'); r.add_data_validation(dv); dv.add("B4")
r["A5"] = "Mein Warum"; r["A5"].font = Font(name=F, bold=True)
r["B5"] = "Notgroschen aufbauen und Kreditkarte abbezahlen"; inp(r["B5"]); r.merge_cells("B5:D5")
r["A6"] = "Mein Sparziel (€)"; r["A6"].font = Font(name=F, bold=True); r["B6"] = 2000; inp(r["B6"], EUR)
head(r, 8, ["❌ Das kaufe ich NICHT", "✅ Das ist erlaubt", "⚠️ Ausnahmen / Ersatzregel"], col=1)
nein = ["Neue Kleidung (außer Ersatz)", "Deko & Kerzen", "Make-up, solange noch etwas da ist", "Bücher (→ Bücherei!)",
        "Gadgets & Technik", "Coffee to go", "Lieferdienst"]
ja = ["Lebensmittel & Drogerie-Basics", "Ersatz für Kaputtes", "Geschenke (mit Budget)", "Erlebnisse mit Freunden",
      "Gesundheit", "Hobby-Material, das ich schon angefangen habe", None]
aus = ["Kleidung: 1 rein = 1 raus", "Lieferdienst: max. 1× im Monat", "Kaputt? Erst reparieren, dann gebraucht kaufen",
       "Wunsch? → 30 Tage auf die Wunschliste", None, None, None]
for i in range(15):
    for c, lst in enumerate((nein, ja, aus), start=1):
        cell = r.cell(row=9 + i, column=c, value=lst[i] if i < len(lst) else None); inp(cell)
for col in "ABCD": r.column_dimensions[col].width = 42 if col != "D" else 10

# ---------------- No-Spend-Kalender ----------------
k = wb.create_sheet("No-Spend-Kalender")
title(k, "No-Spend-Kalender", "✓ = kein unnötiger Kauf · ✗ = gekauft · leer = noch offen")
head(k, 4, ["Monat"] + [str(d) for d in range(1, 32)] + ["✓ Tage", "✗ Tage", "Quote"])
for m in range(12):
    row = 5 + m
    c = k.cell(row=row, column=1, value=MON[m]); c.font = Font(name=F, bold=True); c.border = BOX
    days = calendar.monthrange(JAHR, m + 1)[1]
    for d in range(1, 32):
        cell = k.cell(row=row, column=1 + d)
        if d <= days:
            inp(cell); cell.alignment = CENTER
        else:
            cell.fill = PatternFill("solid", fgColor=GRAU); cell.border = BOX
    k.cell(row=row, column=33, value=f'=COUNTIF(B{row}:AF{row},"✓")')
    k.cell(row=row, column=34, value=f'=COUNTIF(B{row}:AF{row},"✗")')
    k.cell(row=row, column=35, value=f'=IF(AG{row}+AH{row}=0,"",AG{row}/(AG{row}+AH{row}))')
    for c in (33, 34, 35): calc(k.cell(row=row, column=c), "0%" if c == 35 else "0", c == 33)
# Beispiel: erste Januartage
for d, v in enumerate(["✓", "✓", "✗", "✓", "✓", "✓", "✓"], start=1):
    k.cell(row=5, column=1 + d, value=v)
k["A17"] = "Gesamt"; k["A17"].font = Font(name=F, bold=True)
k["AG17"] = "=SUM(AG5:AG16)"; k["AH17"] = "=SUM(AH5:AH16)"; k["AI17"] = '=IF(AG17+AH17=0,"",AG17/(AG17+AH17))'
for ref, fmt in (("AG17", "0"), ("AH17", "0"), ("AI17", "0%")): calc(k[ref], fmt, True)
dv = DataValidation(type="list", formula1='"✓,✗"', allow_blank=True); k.add_data_validation(dv); dv.add("B5:AF16")
k.conditional_formatting.add("B5:AF16", FormulaRule(formula=['B5="✓"'], fill=PatternFill("solid", fgColor=GRUEN)))
k.conditional_formatting.add("B5:AF16", FormulaRule(formula=['B5="✗"'], fill=PatternFill("solid", fgColor="F8C9C4")))
k.conditional_formatting.add("AI5:AI17", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=PETROL))
k.column_dimensions["A"].width = 12
for c in range(2, 33): k.column_dimensions[k.cell(row=1, column=c).column_letter].width = 3.6
for col in ("AG", "AH", "AI"): k.column_dimensions[col].width = 8
k.freeze_panes = "B5"

# ---------------- Nicht gekauft ----------------
n = wb.create_sheet("Nicht gekauft")
title(n, "Nicht gekauft = gespart 💪", "Jedes Mal, wenn du etwas NICHT kaufst: eintragen")
kats = ["Kleidung & Schuhe", "Beauty & Drogerie", "Deko & Wohnen", "Technik & Gadgets", "Essen to go & Lieferdienst",
        "Bücher & Medien", "Hobby", "Sonstiges"]
n["H3"] = "Kategorien"; n["H3"].font = Font(name=F, bold=True, size=9, color="888888")
for i, kt in enumerate(kats): inp(n.cell(row=4 + i, column=8, value=kt))
head(n, 4, ["Datum", "Was hast du nicht gekauft?", "Kategorie", "Preis (€)", "Monat (auto)"])
R0, R1 = 5, 504
bsp = [(dt.date(JAHR, 1, 3), "Pullover im Sale", "Kleidung & Schuhe", 39.99), (dt.date(JAHR, 1, 6), "Coffee to go (3×)", "Essen to go & Lieferdienst", 11.70),
       (dt.date(JAHR, 1, 9), "Duftkerze", "Deko & Wohnen", 18.90), (dt.date(JAHR, 1, 14), "Pizza bestellt? Nein, selbst gekocht", "Essen to go & Lieferdienst", 24.50)]
for i in range(R1 - R0 + 1):
    row = R0 + i
    for c in (1, 2, 3, 4): inp(n.cell(row=row, column=c))
    n.cell(row=row, column=1).number_format = "DD.MM.YYYY"; n.cell(row=row, column=4).number_format = EUR
    n.cell(row=row, column=5, value=f'=IF(A{row}="","",MONTH(A{row}))'); n.cell(row=row, column=5).font = Font(name=F, color="555555")
for i, b in enumerate(bsp):
    for c, v in enumerate(b, start=1): n.cell(row=R0 + i, column=c, value=v)
d = DataValidation(type="list", formula1=f"$H$4:$H${3+len(kats)}", allow_blank=True); n.add_data_validation(d); d.add(f"C{R0}:C{R1}")
for col, wd in zip("ABCDEFGH", (12, 40, 26, 12, 9, 3, 3, 26)): n.column_dimensions[col].width = wd
n.freeze_panes = "A5"
NC = lambda col: f"'Nicht gekauft'!${col}${R0}:${col}${R1}"

# ---------------- Wunschliste ----------------
w = wb.create_sheet("Wunschliste")
title(w, "Wunschliste – die 30-Tage-Regel", "Nicht sofort kaufen. Erst draufschreiben. Nach 30 Tagen entscheiden.")
head(w, 4, ["Eingetragen am", "Was?", "Preis (€)", "Frühestens kaufen am", "Noch Tage", "Entscheidung"])
W0, W1 = 5, 104
for i in range(W1 - W0 + 1):
    row = W0 + i
    for c in (1, 2, 3, 6): inp(w.cell(row=row, column=c))
    w.cell(row=row, column=1).number_format = "DD.MM.YYYY"; w.cell(row=row, column=3).number_format = EUR
    w.cell(row=row, column=4, value=f'=IF(A{row}="","",A{row}+30)'); calc(w.cell(row=row, column=4), "DD.MM.YYYY")
    w.cell(row=row, column=5, value=f'=IF(OR(A{row}="",F{row}<>""),"",IF(D{row}-TODAY()<=0,"Entscheiden!",D{row}-TODAY()))'); calc(w.cell(row=row, column=5))
for i, (a, b, c, e) in enumerate([(dt.date(JAHR, 1, 2), "Neue Kopfhörer", 129, "Nicht mehr gewollt ✓"), (dt.date(JAHR, 1, 10), "Winterstiefel (alte kaputt)", 89, "Gekauft"),
                                   (dt.date(JAHR, 1, 20), "Kaffeemaschine", 249, None)]):
    for col, v in enumerate((a, b, c), start=1): w.cell(row=W0 + i, column=col, value=v)
    if e: w.cell(row=W0 + i, column=6, value=e)
d = DataValidation(type="list", formula1='"Gekauft,Nicht mehr gewollt ✓"', allow_blank=True); w.add_data_validation(d); d.add(f"F{W0}:F{W1}")
w.conditional_formatting.add(f"A{W0}:F{W1}", FormulaRule(formula=[f'$F{W0}="Nicht mehr gewollt ✓"'], fill=PatternFill("solid", fgColor=GRUEN)))
w["H4"] = "Nicht mehr gewollt – gespart"; w["H4"].font = Font(name=F, bold=True)
w["H5"] = f'=SUMIF(F{W0}:F{W1},"Nicht mehr gewollt ✓",C{W0}:C{W1})'; calc(w["H5"], EUR, True)
for col, wd in zip("ABCDEFGH", (15, 34, 12, 19, 13, 24, 3, 28)): w.column_dimensions[col].width = wd
w.freeze_panes = "A5"

# ---------------- Übersicht ----------------
o = wb.create_sheet("Übersicht")
title(o, f"Mein No-Buy-Jahr {JAHR} – Übersicht", "Automatisch aus allen Blättern")
o["A4"] = "Gespart gesamt"; o["A4"].font = Font(name=F, bold=True)
o["B4"] = f"=SUM({NC('D')})+Wunschliste!H5"; calc(o["B4"], EUR, True); o["B4"].font = Font(name=F, bold=True, size=16, color=PETROL)
o["A5"] = "Sparziel"; o["A5"].font = Font(name=F, bold=True); o["B5"] = "='Meine Regeln'!B6"; calc(o["B5"], EUR)
o["A6"] = "Fortschritt"; o["A6"].font = Font(name=F, bold=True); o["B6"] = "=IF(B5=0,0,MIN(1,B4/B5))"; calc(o["B6"], "0%", True)
o.conditional_formatting.add("B6", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=PETROL))
o["A7"] = "No-Spend-Tage"; o["A7"].font = Font(name=F, bold=True); o["B7"] = "='No-Spend-Kalender'!AG17"; calc(o["B7"], "0", True)
head(o, 9, ["Monat", "Nicht gekauft (€)", "No-Spend-Tage"])
for m in range(12):
    row = 10 + m
    calc(o.cell(row=row, column=1, value=MON[m][:3]), None, True)
    calc(o.cell(row=row, column=2, value=f"=SUMIFS({NC('D')},{NC('E')},{m+1})"), EUR)
    calc(o.cell(row=row, column=3, value=f"='No-Spend-Kalender'!AG{5+m}"), "0")
head(o, 9, ["Kategorie", "Gespart (€)"], col=5)
for i, kt in enumerate(kats):
    row = 10 + i
    calc(o.cell(row=row, column=5, value=f"='Nicht gekauft'!H{4+i}"))
    calc(o.cell(row=row, column=6, value=f"=IF(E{row}=\"\",0,SUMIFS({NC('D')},{NC('C')},E{row}))"), EUR)
for col, wd in zip("ABCDEF", (16, 18, 15, 3, 28, 14)): o.column_dimensions[col].width = wd
ch = BarChart(); ch.title = "Gespart pro Monat"; ch.height = 7; ch.width = 16; ch.legend = None
ch.add_data(Reference(o, min_col=2, min_row=9, max_row=21), titles_from_data=True)
ch.set_categories(Reference(o, min_col=1, min_row=10, max_row=21)); o.add_chart(ch, "H4")

for s in wb.worksheets: s.sheet_properties.tabColor = PETROL
out = sys.argv[1] if len(sys.argv) > 1 else "produkt/No-Buy-Jahr_2027.xlsx"
wb.save(out); print("gespeichert:", out)
