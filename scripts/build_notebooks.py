"""Generate and execute 3 notebooks (0 errors required)."""
from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NB = {
"01_data_sources_and_quality": [
 ("md", "# 01 — Sumber data & kualitas\n\n20 indikator dari BPS, BI, BKPM, Kemenkeu, Kemnaker. Setiap baris membawa penerbit, URL, tanggal akses 17 Des 2026, dan catatan revisi."),
 ("code", "import pandas as pd\nind = pd.read_csv('../data/manual/indicators.csv')\nind[['indicator','publisher','source_type','latest_period']].to_string()"),
 ("code", "print('Indikator:', len(ind))\nprint(ind['pillar'].value_counts().to_string())\nprint('Tanpa baseline numerik (dikeluarkan dari indeks):', ind[ind['baseline'].isna()]['indicator'].tolist())"),
 ("md", "## Peringatan kualitas\n- PHK: metode berubah 2025 (laporan dinas → JKP); 6 bulan terakhir dinamis.\n- Realisasi investasi BKPM ≠ FDI neraca pembayaran.\n- Sebagian angka dari pelaporan sekunder atas rilis resmi — ditandai di `source_type`."),
],
"02_scorecard_and_composite_index": [
 ("md", "# 02 — Scorecard & Indeks Iklim Bisnis\n\nKonstruksi analitis, bukan statistik resmi. Skor = arah × perubahan/skala, dibatasi [-2, 2]."),
 ("code", "import sys; sys.path.insert(0,'..')\nimport pandas as pd\nfrom src.metrics import composite, indicator_scores, ALT_WEIGHTS\nind = pd.read_csv('../data/manual/indicators.csv')\nindicator_scores(ind)[['pillar','indicator','baseline','latest','score']].round(2).to_string()"),
 ("code", "c = composite(ind); a = composite(ind, ALT_WEIGHTS)\nprint(f\"Indeks utama: {c['index']:.2f}\")\nprint(f\"Sensitivitas bobot sama: {a['index']:.2f}\")\nprint(c['pillars'].round(3).to_string(index=False))"),
 ("md", "Pertumbuhan & permintaan (+1,11) dan investasi (+0,66) mengangkat indeks; pembiayaan & eksternal (−0,94) menahannya."),
],
"03_sectors_regions_consumers_scenarios": [
 ("md", "# 03 — Sektor, wilayah, konsumen & skenario 2027"),
 ("code", "import pandas as pd\nfor f in ['investment_sectors','investment_provinces','phk_provinces','trade_partners']:\n    print(f); print(pd.read_csv(f'../data/manual/{f}.csv').to_string(index=False)); print()"),
 ("code", "phk = pd.read_csv('../data/manual/phk_provinces.csv')\nprint(f\"5 provinsi teratas = {phk.head(5)['workers'].sum()/80801*100:.1f}% dari PHK tercatat\")"),
 ("md", "## Skenario 2027 (asumsi, bukan ramalan)\n- **Basis**: pertumbuhan BI 5,2–6,0%, inflasi sasaran 2,5±1%, tarif ART 19% berlaku.\n- **Naik**: Section 301 tidak menambah beban, rupiah stabil, kredit konsumsi pulih.\n- **Turun**: tarif tambahan hingga 18% diterapkan, BI-Rate naik lagi, defisit melebar."),
],
}
for name, cells in NB.items():
    nb = nbf.v4.new_notebook()
    nb.cells = [nbf.v4.new_markdown_cell(s) if t == "md" else nbf.v4.new_code_cell(s) for t, s in cells]
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    NotebookClient(nb, timeout=120, resources={"metadata": {"path": str(ROOT / "notebooks")}}).execute()
    nbf.write(nb, ROOT / "notebooks" / f"{name}.ipynb")
    errs = sum(1 for c in nb.cells for o in c.get("outputs", []) if o.get("output_type") == "error")
    print(name, "errors:", errs)
    assert errs == 0
