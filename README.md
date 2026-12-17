# Indonesia Business Climate Monitor — Oktober 2024 s.d. Desember 2026

![Python](https://img.shields.io/badge/Python-3.12-blue) ![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458) ![SQL](https://img.shields.io/badge/SQL-DuckDB-yellow) ![Jupyter](https://img.shields.io/badge/Jupyter-notebooks-orange) ![Excel](https://img.shields.io/badge/Excel-dashboard-green) ![Tests](https://img.shields.io/badge/pytest-7%20passed-brightgreen)

Monitor iklim bisnis Indonesia sejak pelantikan Presiden Prabowo Subianto (20 Oktober 2024) hingga 17 Desember 2026, dibangun dari 20 indikator resmi BPS, Bank Indonesia, BKPM, Kementerian Keuangan, dan Kemnaker. Analisis netral berbasis data: fakta, interpretasi, dan skenario dipisahkan; tidak ada klaim kausalitas politik.

## Sekilas (at a glance)

- **Indeks Iklim Bisnis komposit: 101,2** (baseline Okt 2024 = 100; sensitivitas bobot sama 101,0). Konstruksi analitis, bukan statistik resmi.
- Pertumbuhan PDB **5,47% yoy** (TW III 2026), PMI manufaktur **54,8** (Nov 2026, tertinggi ±5 tahun), investasi Jan–Sep 2026 **Rp1.539,2 T** dengan hilirisasi **31,2%**.
- Sisi tekanan: rupiah **Rp18.415/USD** (15 Des 2026), BI-Rate naik ke **6,25%** setelah sempat 4,75%, surplus dagang Jan–Okt menyusut ke **US$12,26 M**, PHK tercatat **80.801** pekerja (Jan–Nov 2026, laporan JKP).
- Konsumen masih optimistis (IKK 119,7) tetapi inflasi pangan 4,52% dan kredit konsumsi hanya tumbuh 4,44% yoy menandakan daya beli kelas menengah tertekan.

![Ringkasan visual](outputs/figures/00_ringkasan_visual.png)

## Pertanyaan bisnis

1. Apakah headline pertumbuhan ditopang permintaan domestik yang sehat atau belanja pemerintah dan hilirisasi?
2. Di sektor dan provinsi mana permintaan serta lapangan kerja terkonsentrasi, dan di mana tekanannya?
3. Apa yang harus dipantau perusahaan dan pencari kerja memasuki 2027 (tarif AS, suku bunga, fiskal)?

## Scorecard baseline vs terbaru

| Pilar | Indikator | Baseline | Terbaru | Skor |
|---|---|---|---|---|
| Pertumbuhan & permintaan | Pertumbuhan PDB (yoy) | 4.95 (Triwulan III 2024) | 5.47 (Triwulan III 2026) | +1.04 |
| Pertumbuhan & permintaan | PMI Manufaktur S&P Global | 49.2 (Oktober 2024) | 54.8 (November 2026) | +2.00 |
| Pertumbuhan & permintaan | Pertumbuhan konsumsi rumah tangga (yoy) | 4.89 (Triwulan III 2025) | 5.04 (Triwulan III 2026) | +0.30 |
| Investasi & industri | Porsi hilirisasi dari realisasi investasi | 23.8 (Jan-Des 2024) | 31.2 (Jan-Sep 2026) | +1.85 |
| Investasi & industri | Porsi investasi luar Jawa | 52.2 (Jan-Des 2024) | 50.6 (Jan-Sep 2026) | -0.53 |
| Investasi & industri | Realisasi investasi vs target tahunan | — (Jan-Des 2024 (103,9%)) | 75.4 (Jan-Sep 2026) | dikeluarkan |
| Konsumen & pasar kerja | Inflasi IHK (yoy) | 1.71 (Oktober 2024) | 3.01 (November 2026) | -1.30 |
| Konsumen & pasar kerja | Indeks Keyakinan Konsumen | 121.1 (Oktober 2024) | 119.7 (November 2026) | -0.47 |
| Konsumen & pasar kerja | Tingkat Pengangguran Terbuka | 4.91 (Agustus 2024) | 4.75 (Agustus 2026) | +0.53 |
| Konsumen & pasar kerja | Porsi pekerja informal | 57.95 (Agustus 2024) | 57.93 (Agustus 2026) | +0.02 |
| Konsumen & pasar kerja | Rata-rata upah buruh | 3.27 (Agustus 2024) | 3.42 (Agustus 2026) | +1.00 |
| Konsumen & pasar kerja | Pekerja ter-PHK tercatat | 77965 (Jan-Des 2024) | 80801 (Jan-Nov 2026) | -0.19 |
| Pembiayaan & eksternal | BI-Rate | 6 (Oktober 2024) | 6.25 (16 Desember 2026) | -0.50 |
| Pembiayaan & eksternal | Rupiah per dolar AS | 15690 (31 Oktober 2024) | 18415 (15 Desember 2026) | -2.00 |
| Pembiayaan & eksternal | Cadangan devisa | 151.2 (Oktober 2024) | 147.9 (November 2026) | -0.41 |
| Pembiayaan & eksternal | Pertumbuhan kredit perbankan (yoy) | 13.21 (Oktober 2026) | 13.79 (November 2026) | +0.19 |
| Pembiayaan & eksternal | Surplus neraca perdagangan Jan-Okt | 35.92 (Jan-Okt 2025) | 12.26 (Jan-Okt 2026) | -1.97 |
| Fiskal & kebijakan | Defisit APBN | 2.29 (Realisasi 2024) | 2.85 (Outlook 2026) | -1.40 |
| Fiskal & kebijakan | Realisasi penerimaan pajak vs target | — (Jan-Nov 2026 (posisi)) | 85.5 (Jan-Nov 2026) | dikeluarkan |
| Fiskal & kebijakan | Realisasi MBG (penerima manfaat) | 0 (Januari 2025 (peluncuran)) | 58.6 (November 2026) | +1.95 |

Skor indikator = arah × (terbaru − baseline) / skala, dibatasi [−2, 2]. Pilar = rata-rata indikatornya; indeks = 100 + 5 × rata-rata tertimbang pilar (Pertumbuhan 25%, Investasi 20%, Konsumen & kerja 25%, Pembiayaan & eksternal 20%, Fiskal 10%). Dua indikator dikeluarkan dari indeks karena baseline tidak sebanding (ditandai di tabel).

## Temuan utama per pilar

- **Pertumbuhan & permintaan (+1,11)** — PDB naik dari 4,95% ke 5,47% yoy; konsumsi RT 5,04% (porsi 51,97% PDB), PMTB 6,06%, konsumsi pemerintah 8,95%. PMI berbalik dari kontraksi 49,2 ke ekspansi kuat 54,8.
- **Investasi & industri (+0,66)** — Realisasi Jan–Sep 2026 Rp1.539,2 T (75,4% target), menyerap 2,19 juta pekerja. Hilirisasi Rp480 T (31,2%, mineral Rp335,1 T); luar Jawa 50,6% (turun dari 52,2% di 2024). Sektor gabungan terbesar: transportasi/pergudangan/telekomunikasi Rp269,2 T.
- **Konsumen & pasar kerja (−0,07)** — Inflasi 3,01% (pangan 4,52%) vs 1,71% di baseline; IKK turun tipis ke 119,7 dan indeks ketersediaan lapangan kerja ke 103,7. TPT membaik ke 4,75%, tetapi 57,93% pekerja informal dan setengah penganggur naik ke 8,68%. Upah nominal Rp3,42 juta naik lebih lambat dari inflasi kumulatif.
- **Pembiayaan & eksternal (−0,94)** — Pilar terlemah: rupiah melemah ±17% dari baseline, BI-Rate naik 150 bps sepanjang 2026, cadangan devisa turun ke US$147,9 M (5,2 bulan impor), surplus dagang menyusut 66% yoy. Penopangnya: kredit tumbuh 13,79% yoy (investasi 19,33%), meski kredit konsumsi hanya 4,44%.
- **Fiskal & kebijakan (+0,28)** — Pendapatan Jan–Nov 2026 Rp2.919 T (92,6% target) ditopang PNBP 132,2% target; pajak tertinggal di 85,5%. Belanja Rp3.383,7 T, subsidi+kompensasi Rp475,3 T, defisit outlook 2,85% PDB. MBG menjangkau 58,6 juta penerima (Rp194,3 T); KUR tersalur Rp299,2 T ke 4,6 juta debitur.

## Peta peluang & risiko sektor–wilayah

- **Peluang**: hilirisasi mineral (Sulawesi Tengah PMA Rp110 T, Maluku Utara Rp91,9 T), Jawa Barat (PMA Rp139,2 T), transportasi/telekomunikasi, dan rantai pasok MBG/KUR. Keterampilan yang relevan: data/IT support untuk manufaktur dan logistik, administrasi proyek, kepatuhan ekspor.
- **Risiko**: PHK terkonsentrasi di Jawa (Jawa Barat 16.764; Banten 10.197; 5 provinsi teratas = 59,4% PHK tercatat), manufaktur padat karya yang terpapar tarif AS, konsumsi diskresioner, dan ketergantungan surplus pada AS (US$15,95 M) berbanding defisit ke China (US$23,65 M).

## Skenario 2027 (asumsi, bukan ramalan)

| Skenario | Asumsi kunci | Implikasi |
|---|---|---|
| Basis | Pertumbuhan BI 5,2–6,0%, inflasi 2,5±1%, tarif ART 19% | Ekspansi berlanjut; biaya dana tetap tinggi |
| Naik | Section 301 tidak menambah tarif, rupiah stabil | Kredit konsumsi & manufaktur ekspor pulih |
| Turun | Tarif tambahan hingga 18%, BI-Rate naik lagi | Tekanan PHK padat karya, defisit melebar |

## Galeri

![Indeks pilar](outputs/figures/01_indeks_pilar.png)
![Pertumbuhan](outputs/figures/02_pertumbuhan.png)
![Investasi](outputs/figures/03_investasi.png)
![Konsumen](outputs/figures/04_konsumen_kerja.png)
![Eksternal](outputs/figures/05_eksternal.png)
![Fiskal](outputs/figures/06_fiskal.png)
![PHK & perdagangan](outputs/figures/07_phk_perdagangan.png)

## Keahlian yang ditunjukkan

- **Python & pandas** — pipeline reproduksibel dari transkripsi rilis resmi sampai figur dan dashboard.
- **DuckDB SQL** — pemodelan 20 indikator dalam database analitis; 7 query SQL (scorecard, indeks pilar, investasi sektor/provinsi, PHK provinsi, fiskal, perdagangan) terekonsiliasi ke pandas.
- **Konstruksi indeks komposit** — skor pilar transparan terhadap baseline Oktober 2024, dengan bobot terpublikasi dan uji sensitivitas bobot sama.
- **Statistik resmi multi-lembaga** — BPS, Bank Indonesia, BKPM, Kementerian Keuangan, dan Kemnaker; periode, satuan, dan catatan revisi dinyatakan per indikator.
- **Dashboard Excel** — 7 sheet dengan formula hidup, chart native, dan conditional formatting.
- **Visualisasi & komunikasi bisnis** — hero dashboard dan 7 figur Bahasa Indonesia 300 dpi, notebook tereksekusi, executive summary, dan pengujian pytest.

## Deliverables

| Deliverable | Isi |
|---|---|
| `scripts/` | Pipeline reproduksibel: ekstraksi sumber, pembangunan dataset, figur, dashboard Excel, notebook, social preview |
| `src/` | Modul indeks komposit dan gaya visual bersama |
| `sql/` + `outputs/sql/` | 7 query DuckDB dan outputnya, terekonsiliasi ke pandas |
| `notebooks/` | 3 notebook tereksekusi, 0 error (sumber & kualitas data; scorecard & indeks; sektor, wilayah, konsumen & skenario) |
| `outputs/figures/` | Hero dashboard + 7 figur 300 dpi |
| `outputs/indonesia_business_climate_dashboard.xlsx` | Dashboard Excel 7 sheet |
| `outputs/executive_summary.md` | Ringkasan eksekutif Bahasa Indonesia |
| `docs/` | [Metodologi](docs/methodology.md), [kamus data](docs/data_dictionary.md), [sumber per indikator](docs/sources.md), [social preview](docs/social-preview.png) |

## Reproduksi

```bash
pip install -r requirements.txt
python scripts/extract_sources.py
python scripts/build_dataset.py
python scripts/make_figures.py
python scripts/build_dashboard.py
python scripts/build_notebooks.py
python scripts/make_social_preview.py
pytest -q
```

## Metodologi

Definisi skor indikator, skala, bobot pilar, aturan data hilang, dan uji sensitivitas dijelaskan di [docs/methodology.md](docs/methodology.md). Kamus data ada di [docs/data_dictionary.md](docs/data_dictionary.md).

## Keterbatasan

Data Desember 2026 belum tersedia untuk sebagian besar seri (periode terbaru dinyatakan per indikator). PHK berbasis laporan JKP sejak 2025 sehingga tidak sebanding penuh dengan 2024 dan 6 bulan terakhir dinamis. Realisasi investasi BKPM berbeda dari FDI neraca pembayaran. Sebagian angka ditranskrip dari pelaporan sekunder atas rilis resmi dan ditandai apa adanya. Indeks komposit bergantung pada pilihan skala dan bobot penulis. IHSG, yield SBN 10 tahun, kemiskinan, dan penyusutan kelas menengah tidak dimasukkan karena seri resmi yang dapat diverifikasi tidak diperoleh saat pengumpulan.

## Sumber

Lihat [docs/sources.md](docs/sources.md) untuk tabel sumber lengkap per indikator.

## Penulis

Ralphi Adam Subekti — S1 Informatika, Universitas Telkom. [GitHub](https://github.com/RalphiAdam222)
