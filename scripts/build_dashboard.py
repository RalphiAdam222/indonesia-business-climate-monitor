"""Excel dashboard: 7 sheets, live formulas, native charts, conditional formatting."""
import json
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
NAVY, TEAL = "173A5E", "0E7C7B"
score = pd.read_csv(ROOT / "outputs" / "scorecard.csv")
summary = json.loads((ROOT / "outputs" / "build_summary.json").read_text())
wb = Workbook()

def style_header(ws, row, n):
    for c in range(1, n + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", wrap_text=True)

def widths(ws, spec):
    for i, w in enumerate(spec, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def table(ws, df, title):
    ws["A1"] = title; ws["A1"].font = Font(size=14, bold=True, color=NAVY)
    for j, col in enumerate(df.columns, 1):
        ws.cell(row=2, column=j, value=col)
    style_header(ws, 2, len(df.columns))
    for i, (_, r) in enumerate(df.iterrows(), 3):
        for j, v in enumerate(r, 1):
            ws.cell(row=i, column=j, value=None if pd.isna(v) else v)
    ws.freeze_panes = "A3"

# Dashboard
ws = wb.active; ws.title = "Dashboard"; widths(ws, [34, 22, 34, 22])
ws["A1"] = "Indonesia Business Climate Monitor — Okt 2024 s.d. Des 2026"
ws["A1"].font = Font(size=16, bold=True, color=NAVY)
ws["A2"] = "Indeks komposit (baseline Okt 2024 = 100)"; ws["B2"] = round(summary["composite_index"], 2)
ws["A3"] = "Sensitivitas bobot sama"; ws["B3"] = round(summary["equal_weight_index"], 2)
ws["A4"] = "PDB TW III 2026 (yoy)"; ws["B4"] = 5.47
ws["A5"] = "PMI Nov 2026"; ws["B5"] = 54.8
ws["A6"] = "Rupiah/USD 15 Des 2026"; ws["B6"] = 18415
for r in range(2, 7):
    ws.cell(row=r, column=1).font = Font(bold=True)
    ws.cell(row=r, column=2).fill = PatternFill("solid", fgColor="E6F2F2")
pillars = pd.DataFrame(summary["pillars"])
ws["A8"] = "Pilar"; ws["B8"] = "Skor"; style_header(ws, 8, 2)
for i, (_, r) in enumerate(pillars.iterrows(), 9):
    ws.cell(row=i, column=1, value=r["pillar"]); ws.cell(row=i, column=2, value=round(r["pillar_score"], 3))
ws["A15"] = "Catatan: indeks komposit adalah konstruksi analitis, bukan statistik resmi."
chart = BarChart(); chart.type = "bar"; chart.title = "Skor per pilar"
chart.add_data(Reference(ws, min_col=2, min_row=8, max_row=13), titles_from_data=True)
chart.set_categories(Reference(ws, min_col=1, min_row=9, max_row=13))
ws.add_chart(chart, "D2")

# Scorecard with live change/score formulas
ws = wb.create_sheet("Scorecard")
cols = ["pillar","indicator","unit","baseline_period","baseline","latest_period","latest","direction","scale"]
df = score[cols].copy(); df["change"] = None; df["score"] = None
table(ws, df, "Scorecard baseline vs terbaru (formula hidup di kolom J:K)")
widths(ws, [26, 42, 14, 20, 14, 20, 14, 10, 10, 14, 14])
for r in range(3, 3 + len(df)):
    ws.cell(row=r, column=10, value=f'=IF(E{r}="","",G{r}-E{r})')
    ws.cell(row=r, column=11, value=f'=IF(E{r}="","",MAX(-2,MIN(2,H{r}*J{r}/I{r})))')
ws.conditional_formatting.add(f"K3:K{2+len(df)}",
    ColorScaleRule(start_type="num", start_value=-1, start_color="F2B8A0",
                   end_type="num", end_value=1, end_color="A8D8D8"))

def pillar_sheet(name, pillars_list, title):
    ws = wb.create_sheet(name)
    sub = score[score["pillar"].isin(pillars_list)][["pillar","indicator","unit","baseline_period","baseline","latest_period","latest","change","score"]]
    table(ws, sub, title); widths(ws, [26, 42, 14, 20, 14, 20, 14, 14, 12])
    return ws

ws = pillar_sheet("Macro & Consumer", ["Pertumbuhan & permintaan", "Konsumen & pasar kerja"], "Makro, konsumen & pasar kerja")
ch = BarChart(); ch.title = "Skor indikator makro & konsumen"
ch.add_data(Reference(ws, min_col=9, min_row=2, max_row=2+9), titles_from_data=True)
ch.set_categories(Reference(ws, min_col=2, min_row=3, max_row=11)); ws.add_chart(ch, "A14")

ws = wb.create_sheet("Investment")
sec = pd.read_csv(ROOT/"data/manual/investment_sectors.csv")
prov = pd.read_csv(ROOT/"data/manual/investment_provinces.csv")
table(ws, sec, "Investasi per sektor Jan–Sep 2026 (Rp triliun)"); widths(ws, [52, 16, 14])
r0 = len(sec) + 5
ws.cell(row=r0, column=1, value="Provinsi tujuan").font = Font(bold=True, color=NAVY)
for i, (_, r) in enumerate(prov.iterrows(), r0 + 1):
    ws.cell(row=i, column=1, value=r["province_source"]); ws.cell(row=i, column=2, value=r["rp_triliun"])
ch = BarChart(); ch.type = "bar"; ch.title = "Investasi per sektor"
ch.add_data(Reference(ws, min_col=2, min_row=2, max_row=2+len(sec)), titles_from_data=True)
ch.set_categories(Reference(ws, min_col=1, min_row=3, max_row=2+len(sec))); ws.add_chart(ch, "E2")

ws = wb.create_sheet("Labour & PHK")
phk = pd.read_csv(ROOT/"data/manual/phk_provinces.csv"); phk["share_pct"] = None
table(ws, phk, "PHK tercatat Jan–Nov 2026 per provinsi (laporan JKP, dinamis)"); widths(ws, [26, 16, 14])
for r in range(3, 3 + len(phk)):
    ws.cell(row=r, column=3, value=f"=B{r}/80801*100")
ws.conditional_formatting.add(f"B3:B{2+len(phk)}",
    CellIsRule(operator="greaterThan", formula=["7000"], fill=PatternFill("solid", fgColor="F2B8A0")))
ch = BarChart(); ch.type = "bar"; ch.title = "PHK per provinsi"
ch.add_data(Reference(ws, min_col=2, min_row=2, max_row=2+len(phk)), titles_from_data=True)
ch.set_categories(Reference(ws, min_col=1, min_row=3, max_row=2+len(phk))); ws.add_chart(ch, "E2")

ws = wb.create_sheet("Fiscal & External")
fis = pd.read_csv(ROOT/"data/manual/fiscal.csv"); fis["pct_of_target"] = None
table(ws, fis, "APBN Jan–Nov 2026 vs target (Rp triliun)"); widths(ws, [34, 16, 24, 16])
for r in range(3, 3 + len(fis)):
    ws.cell(row=r, column=4, value=f'=IF(B{r}="","",C{r}/B{r}*100)')
ch = BarChart(); ch.type = "bar"; ch.title = "% target APBN"
ch.add_data(Reference(ws, min_col=4, min_row=2, max_row=2+len(fis)), titles_from_data=True)
ch.set_categories(Reference(ws, min_col=1, min_row=3, max_row=2+len(fis))); ws.add_chart(ch, "F2")

ws = wb.create_sheet("Methodology & Sources")
src = score[["indicator","publisher","source_type","latest_period","source_url","note"]]
table(ws, src, "Metodologi & sumber per indikator"); widths(ws, [42, 24, 28, 20, 60, 60])
ws.cell(row=len(src)+4, column=1,
        value="Skor indikator = arah x (terbaru-baseline)/skala, dibatasi [-2,2]. Pilar = rata-rata indikator. "
              "Indeks = 100 + 5 x rata-rata tertimbang pilar. Bobot: Pertumbuhan 25%, Investasi 20%, "
              "Konsumen & kerja 25%, Pembiayaan & eksternal 20%, Fiskal 10%.")

out = ROOT / "outputs" / "indonesia_business_climate_dashboard.xlsx"
wb.save(out); print(out, wb.sheetnames)
