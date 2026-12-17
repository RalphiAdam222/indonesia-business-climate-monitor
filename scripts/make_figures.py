"""Hero dashboard + 7 figures, Bahasa Indonesia, 300 dpi."""
import json, sys
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.plotting import NAVY, TEAL, AMBER, CORAL, GREY, clean, footer

FIG = ROOT / "outputs" / "figures"; FIG.mkdir(parents=True, exist_ok=True)
MANUAL = ROOT / "data" / "manual"
summary = json.loads((ROOT / "outputs" / "build_summary.json").read_text())
pillars = pd.DataFrame(summary["pillars"]).sort_values("pillar_score")
score = pd.read_csv(ROOT / "outputs" / "scorecard.csv")
SRC = "Sumber: BPS, Bank Indonesia, BKPM, Kemenkeu, Kemnaker (rilis resmi; sebagian via pelaporan sekunder). Diakses 17 Des 2026."

def save(fig, name):
    fig.savefig(FIG / name, dpi=300, bbox_inches="tight"); plt.close(fig); print(name)

def pillar_bar(ax):
    colors = [TEAL if v >= 0 else CORAL for v in pillars["pillar_score"]]
    ax.barh(pillars["pillar"], pillars["pillar_score"], color=colors, height=0.58)
    ax.axvline(0, color=NAVY, lw=1)
    for y, v in enumerate(pillars["pillar_score"]):
        ax.text(v + (0.05 if v >= 0 else -0.05), y, f"{v:+.2f}", va="center",
                ha="left" if v >= 0 else "right", fontweight="bold")
    ax.set_xlim(-1.35, 1.55); ax.set_xlabel("Skor pilar (poin; 0 = baseline Okt 2024)")
    clean(ax)

# Hero
fig = plt.figure(figsize=(14, 8.6))
gs = fig.add_gridspec(3, 4, height_ratios=[0.9, 2.1, 2.1], hspace=0.85, wspace=0.55)
fig.suptitle("Iklim Bisnis Indonesia — Oktober 2024 s.d. Desember 2026", fontsize=20, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.935, "Pertumbuhan dan investasi menguat, tetapi rupiah, suku bunga, dan daya beli menekan dari sisi lain",
         ha="center", fontsize=12, color=GREY)
kpis = [("101,2", "Indeks Iklim Bisnis\n(baseline Okt 2024 = 100)", TEAL),
        ("5,47%", "Pertumbuhan PDB\nTW III 2026 (yoy)", NAVY),
        ("54,8", "PMI Manufaktur\nNov 2026, tertinggi 5 tahun", TEAL),
        ("Rp18.415", "Rupiah per USD\n15 Des 2026", CORAL)]
for i, (v, lab, c) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, i]); ax.axis("off")
    ax.text(0.5, 0.72, v, ha="center", fontsize=24, fontweight="bold", color=c)
    ax.text(0.5, 0.22, lab, ha="center", fontsize=10, color=GREY)
    for s in ax.spines.values(): s.set_visible(True); s.set_color(c)
ax = fig.add_subplot(gs[1, :2]); pillar_bar(ax); ax.set_title("Skor per pilar")
ax = fig.add_subplot(gs[1, 2:])
# KPI tiles (not a shared-axis bar chart: the six indicators have different
# units, so plotting them on one axis would be misleading).
from matplotlib.patches import FancyBboxPatch
tiles = [("5,47%", "PDB (yoy)\nTW III 2026", TEAL),
         ("54,8", "PMI Manufaktur\nNov 2026", TEAL),
         ("3,01%", "Inflasi (yoy)\nNov 2026", AMBER),
         ("119,7", "IKK\nNov 2026", NAVY),
         ("6,25%", "BI-Rate\n16 Des 2026", CORAL),
         ("13,79%", "Kredit (yoy)\nNov 2026", TEAL)]
ax.set_xlim(0, 3); ax.set_ylim(0, 2); ax.axis("off")
ax.set_title("Indikator utama terbaru", pad=12)
for i, (value, label, colour) in enumerate(tiles):
    col, row = i % 3, 1 - i // 3  # top row first
    x0, y0 = col + 0.04, row + 0.06
    ax.add_patch(FancyBboxPatch((x0, y0), 0.92, 0.88,
                                boxstyle="round,pad=0.02,rounding_size=0.06",
                                facecolor="white", edgecolor=colour, linewidth=1.8))
    ax.text(x0 + 0.46, y0 + 0.58, value, ha="center", va="center",
            fontsize=17, fontweight="bold", color=colour)
    ax.text(x0 + 0.46, y0 + 0.24, label, ha="center", va="center",
            fontsize=9.5, color=GREY)
ax = fig.add_subplot(gs[2, :2])
phk = pd.read_csv(MANUAL / "phk_provinces.csv").head(6).iloc[::-1]
ax.barh(phk["province"], phk["workers"], color=CORAL)
for y, v in enumerate(phk["workers"]): ax.text(v+250, y, f"{v:,}".replace(",", "."), va="center", fontsize=9)
ax.set_title("PHK Jan–Nov 2026 per provinsi"); ax.set_xlabel("Pekerja (laporan JKP)"); ax.set_xlim(0,19800); clean(ax)
ax = fig.add_subplot(gs[2, 2:])
inv = pd.read_csv(MANUAL / "investment_provinces.csv").head(5).iloc[::-1]
ax.barh(inv["province_source"], inv["rp_triliun"], color=NAVY)
for y, v in enumerate(inv["rp_triliun"]): ax.text(v+2, y, f"Rp{v:.0f} T", va="center", fontsize=9)
ax.set_title("Tujuan PMA terbesar Jan–Sep 2026"); ax.set_xlabel("Rp triliun"); clean(ax)
footer(fig, SRC + " Indeks komposit adalah konstruksi analitis, bukan statistik resmi.")
save(fig, "00_ringkasan_visual.png")

# 01 pillar index
fig, ax = plt.subplots(figsize=(10, 5.2)); pillar_bar(ax)
ax.set_title("Indeks Iklim Bisnis 101,2: ditopang pertumbuhan, ditarik pembiayaan & eksternal")
footer(fig, SRC); save(fig, "01_indeks_pilar.png")

# 02 growth
fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
for ax, (t, b, l, u) in zip(axes, [("PDB (yoy %)",4.95,5.47,"%"),("PMI Manufaktur",49.2,54.8,""),("Konsumsi RT (yoy %)",4.89,5.04,"%")]):
    ax.bar(["Baseline","Terbaru"], [b,l], color=[GREY, TEAL])
    for i,v in enumerate([b,l]): ax.text(i, v+max(b,l)*0.02, f"{v:g}{u}", ha="center", fontweight="bold")
    ax.set_title(t); clean(ax)
fig.suptitle("Permintaan menguat: PDB, PMI, dan konsumsi sama-sama naik", fontweight="bold", color=NAVY)
footer(fig, "Sumber: BPS (PDB TW III), S&P Global via Kemenperin (PMI Nov 2026)."); save(fig, "02_pertumbuhan.png")

# 03 investment
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
sec = pd.read_csv(MANUAL/"investment_sectors.csv").head(5).iloc[::-1]
axes[0].barh(sec["sector"].str.slice(0,38), sec["rp_triliun"], color=TEAL)
axes[0].set_title("Sektor investasi terbesar (Rp T)"); clean(axes[0])
prov = pd.read_csv(MANUAL/"investment_provinces.csv")
axes[1].barh(prov["province_source"].iloc[::-1], prov["rp_triliun"].iloc[::-1], color=NAVY)
axes[1].set_title("Provinsi tujuan PMA & PMDN (Rp T)"); clean(axes[1])
fig.suptitle("Investasi Jan–Sep 2026 Rp1.539 T: hilirisasi 31,2%, luar Jawa 50,6%", fontweight="bold", color=NAVY)
footer(fig, "Sumber: BKPM, realisasi Jan–Sep 2026. Realisasi BKPM ≠ FDI neraca pembayaran."); save(fig, "03_investasi.png")

# 04 consumer & labour
fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
data = [("Inflasi (yoy %)",1.71,3.01),("IKK",121.1,119.7),("TPT (%)",4.91,4.75)]
for ax,(t,b,l) in zip(axes,data):
    ax.bar(["Baseline","Terbaru"],[b,l],color=[GREY,AMBER])
    for i,v in enumerate([b,l]): ax.text(i,v+max(b,l)*0.02,f"{v:g}",ha="center",fontweight="bold")
    ax.set_title(t); clean(ax)
fig.suptitle("Konsumen optimistis, tetapi inflasi pangan dan PHK menekan daya beli", fontweight="bold", color=NAVY)
footer(fig, "Sumber: BPS Nov 2026 & Sakernas Agu 2026; BI Survei Konsumen Nov 2026."); save(fig, "04_konsumen_kerja.png")

# 05 external
fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
data = [("BI-Rate (%)",6.00,6.25),("Rupiah/USD (ribu)",15.69,18.415),("Surplus dagang Jan–Okt (US$ M)",35.92,12.26)]
for ax,(t,b,l) in zip(axes,data):
    ax.bar(["Baseline","Terbaru"],[b,l],color=[GREY,CORAL])
    for i,v in enumerate([b,l]): ax.text(i,v+max(b,l)*0.02,f"{v:g}",ha="center",fontweight="bold")
    ax.set_title(t); clean(ax)
fig.suptitle("Tekanan eksternal: bunga naik, rupiah melemah, surplus dagang menyusut", fontweight="bold", color=NAVY)
footer(fig, "Sumber: BI RDG Des 2026; BPS perdagangan Jan–Okt 2026."); save(fig, "05_eksternal.png")

# 06 fiscal
fig, ax = plt.subplots(figsize=(11, 5.4))
fis = pd.read_csv(MANUAL/"fiscal.csv").dropna(subset=["target_rp_t"]).copy()
fis["pct"] = fis["realised_jan_nov_2026_rp_t"]/fis["target_rp_t"]*100
fis = fis.sort_values("pct")
ax.barh(fis["component"], fis["pct"], color=[TEAL if v>=90 else AMBER if v>=75 else CORAL for v in fis["pct"]])
ax.axvline(100, color=NAVY, ls="--", label="Target APBN")
for y,v in enumerate(fis["pct"]): ax.text(v+1.5,y,f"{v:.1f}%",va="center",fontsize=9)
ax.set_xlabel("% target APBN 2026 (realisasi Jan–Nov)"); ax.legend(frameon=False)
ax.set_title("Fiskal Jan–Nov 2026: PNBP melampaui target, pajak tertinggal")
footer(fig, "Sumber: Kemenkeu APBN KiTa, 14 Des 2026. Defisit outlook 2,85% PDB."); clean(ax); save(fig, "06_fiskal.png")

# 07 PHK + trade
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
phk = pd.read_csv(MANUAL/"phk_provinces.csv").iloc[::-1]
axes[0].barh(phk["province"], phk["workers"], color=CORAL)
axes[0].set_title("PHK tercatat per provinsi (Jan–Nov 2026)"); clean(axes[0])
tr = pd.read_csv(MANUAL/"trade_partners.csv")
axes[1].barh(tr["partner"], tr["balance_usd_bn"], color=[TEAL if v>=0 else CORAL for v in tr["balance_usd_bn"]])
axes[1].axvline(0,color=NAVY,lw=1); axes[1].set_title("Neraca dagang per mitra (US$ miliar)"); clean(axes[1])
fig.suptitle("Risiko terkonsentrasi: PHK di Jawa, surplus bergantung AS, defisit ke China", fontweight="bold", color=NAVY)
footer(fig, "Sumber: Kemnaker Satu Data/JKP (dinamis); BPS Jan–Okt 2026."); save(fig, "07_phk_perdagangan.png")
