"""Transcribe clearly-sourced official-release tables into data/manual/.

Every row carries publisher, source URL and access date. Where only reputable
secondary reporting of an official release was accessible, source_type says so.
Run: python scripts/extract_sources.py
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "manual"
ACCESS = "2026-12-17"

# indicator_id, pillar, indicator, unit, baseline_period, baseline, latest_period, latest,
# direction (+1 higher better, -1 lower better), scale (1 index point), publisher, source_type, url, note
INDICATORS = [
    ("pdb_yoy","Pertumbuhan & permintaan","Pertumbuhan PDB (yoy)","%", "Triwulan III 2024",4.95,"Triwulan III 2026",5.47,1,0.5,"BPS","sekunder atas rilis BPS","https://bakom.go.id/konsumsi-rumah-tangga-kuat-penopang-pertumbuhan-ekonomi-ri-547-persen-di-triwulan-iii-2026/","Konsumsi RT 5,04% yoy, PMTB 6,06%, konsumsi pemerintah 8,95% pada TW III 2026"),
    ("pmi","Pertumbuhan & permintaan","PMI Manufaktur S&P Global","indeks","Oktober 2024",49.2,"November 2026",54.8,1,2.0,"S&P Global via Kemenperin/Bakom","sekunder atas rilis S&P Global","https://bakom.go.id/kalahkan-as-hingga-jepang-pmi-manufaktur-indonesia-cetak-rekor-tertinggi-dalam-5-tahun/","Di atas 50 = ekspansi; tertinggi sejak Nov 2021"),
    ("konsumsi_rt","Pertumbuhan & permintaan","Pertumbuhan konsumsi rumah tangga (yoy)","%","Triwulan III 2025",4.89,"Triwulan III 2026",5.04,1,0.5,"BPS","sekunder atas rilis BPS","https://news.ddtc.co.id/berita/nasional/1823870/belanja-online-melejit-konsumsi-topang-ekonomi-kuartal-iii2026","Pembanding tahun sebelumnya karena baseline TW III 2024 tidak ditranskrip"),
    ("hilirisasi_share","Investasi & industri","Porsi hilirisasi dari realisasi investasi","%","Jan-Des 2024",23.8,"Jan-Sep 2026",31.2,1,4.0,"BKPM","resmi BKPM + sekunder","https://bkpm.go.id/id/info/siaran-pers/serap-2-4-juta-tenaga-kerja-kinerja-investasi-capai-rp-1-714-t","Hilirisasi Jan-Sep 2026 Rp480 T, tumbuh 11,3% yoy"),
    ("luar_jawa_share","Investasi & industri","Porsi investasi luar Jawa","%","Jan-Des 2024",52.2,"Jan-Sep 2026",50.6,1,3.0,"BKPM","resmi BKPM + sekunder","https://ekonomi.bisnis-cdn.com/read/20261020/9/2013985/investasi-ri-tembus-rp1539-triliun-hingga-september-2026-serap-219-juta-tenaga-kerja","Luar Jawa Rp779,4 T dari Rp1.539,2 T"),
    ("investasi_target","Investasi & industri","Realisasi investasi vs target tahunan","% target","Jan-Des 2024 (103,9%)","", "Jan-Sep 2026",75.4,1,15.0,"BKPM","resmi BKPM + sekunder","https://bakom.go.id/realisasi-investasi-hingga-kuartal-iii-sentuh-rp1-539-t-capai-75-persen-dari-target-2026/","Dikeluarkan dari indeks komposit karena periode tidak sebanding penuh; TW III 2026 saja Rp528,7 T, +7,6% yoy"),
    ("inflasi","Konsumen & pasar kerja","Inflasi IHK (yoy)","%","Oktober 2024",1.71,"November 2026",3.01,-1,1.0,"BPS","sekunder atas rilis BPS","https://brief.id/bps-inflasi-november-2026-capai-301-yoy-didorong-3-kelompok-pengeluaran/","Masih dalam sasaran 2,5±1%; pangan 4,52%, transportasi 4,74%"),
    ("ikk","Konsumen & pasar kerja","Indeks Keyakinan Konsumen","indeks","Oktober 2024",121.1,"November 2026",119.7,1,3.0,"Bank Indonesia","resmi BI","https://www.bi.go.id/id/iru/highlight-news/Pages/Survei-Konsumen-November-2026-Keyakinan-Konsumen-Tetap-Terjaga.aspx","IKE 109,3; IEK 130,1; indeks ketersediaan lapangan kerja turun ke 103,7"),
    ("tpt","Konsumen & pasar kerja","Tingkat Pengangguran Terbuka","%","Agustus 2024",4.91,"Agustus 2026",4.75,-1,0.3,"BPS Sakernas","sekunder atas BRS BPS","https://suarkabar.id/bps-pekerja-informal-naik-pengangguran-turun","7,38 juta penganggur dari 155,37 juta angkatan kerja"),
    ("informal","Konsumen & pasar kerja","Porsi pekerja informal","%","Agustus 2024",57.95,"Agustus 2026",57.93,-1,1.0,"BPS Sakernas","resmi BPS (BRS) + sekunder","https://informasi.com/data/infrms-29662/bps-85-juta-wni-bekerja-di-sektor-informal-pekerja-formal-masih-di-bawah-50-persen","85,73 juta informal; setengah penganggur naik ke 8,68%"),
    ("upah","Konsumen & pasar kerja","Rata-rata upah buruh","Rp juta/bulan","Agustus 2024",3.27,"Agustus 2026",3.42,1,0.15,"BPS Sakernas","resmi BPS (BRS) + sekunder","https://detikvisi.id/2026/12/12/membedah-strategi-nasional-tekan-pengangguran-antara-vokasi-industri-hilirisasi-dan-tantangan-738-juta-pencari-kerja/","Nominal; kenaikan 2 tahun di bawah inflasi kumulatif"),
    ("phk","Konsumen & pasar kerja","Pekerja ter-PHK tercatat","orang","Jan-Des 2024",77965,"Jan-Nov 2026",80801,-1,15000,"Kemnaker Satu Data/JKP","sekunder atas data Kemnaker","https://posbali.co.id/kemnaker-catat-80801-pekerja-terkena-phk-hingga-november-2026","METODE BERUBAH: 2024 laporan dinas, 2025+ laporan JKP; 6 bulan terakhir dinamis"),
    ("bi_rate","Pembiayaan & eksternal","BI-Rate","%","Oktober 2024",6.00,"16 Desember 2026",6.25,-1,0.5,"Bank Indonesia","sekunder atas RDG BI","https://www.bareksa.com/berita/saham/2026-12-16/bi-rate-naik-ke-625-ini-dampaknya-ke-reksadana-sbn-dan-emas/amp","Turun ke 4,75% lalu naik 150 bps sepanjang 2026 (5x kenaikan)"),
    ("kurs","Pembiayaan & eksternal","Rupiah per dolar AS","Rp/USD","31 Oktober 2024",15690,"15 Desember 2026",18415,-1,1000,"Bank Indonesia","resmi BI + sekunder RDG","https://www.bi.go.id:443/id/publikasi/ruang-media/news-release/Pages/sp_2624024.aspx","Baseline kurs bid BI; terbaru disebut BI pada RDG Des 2026"),
    ("cadev","Pembiayaan & eksternal","Cadangan devisa","US$ miliar","Oktober 2024",151.2,"November 2026",147.9,1,8.0,"Bank Indonesia","resmi BI + sekunder","https://www.bi.go.id/id/publikasi/ruang-media/news-release/Pages/sp_2624624.aspx","Setara 5,2 bulan impor (Nov 2026) vs 6,6 bulan (Okt 2024)"),
    ("kredit","Pembiayaan & eksternal","Pertumbuhan kredit perbankan (yoy)","%","Oktober 2026",13.21,"November 2026",13.79,1,3.0,"Bank Indonesia","resmi BI + sekunder","https://investor.id/finance/466019/kredit-tumbuh-1379-rekor-baru-dalam-10-tahun-terakhir","Investasi 19,33%, modal kerja 15,84%, konsumsi hanya 4,44%"),
    ("surplus_dagang","Pembiayaan & eksternal","Surplus neraca perdagangan Jan-Okt","US$ miliar","Jan-Okt 2025",35.92,"Jan-Okt 2026",12.26,1,12.0,"BPS","sekunder atas rilis BPS","https://www.bloombergtechnoz.com/detail-news/129418/neraca-dagang-masih-surplus-tapi-penyangga-eksternal-makin-tipis","Ekspor +6,56%, impor +19,71%; defisit migas US$27,76 M"),
    ("defisit","Fiskal & kebijakan","Defisit APBN","% PDB","Realisasi 2024",2.29,"Outlook 2026",2.85,-1,0.4,"Kementerian Keuangan","sekunder atas APBN KiTa","https://investortrust.id/macro/125583/defisit-apbn-per-november-2026-capai-1-8-pdb-pendapatan-negara-masih-kurang-rp-289-1-triliun","Jan-Nov 2026 defisit 1,80% PDB; outlook akhir tahun 2,85%"),
    ("pajak","Fiskal & kebijakan","Realisasi penerimaan pajak vs target","% target","Jan-Nov 2026 (posisi)","", "Jan-Nov 2026",85.5,1,10.0,"Kementerian Keuangan","sekunder atas APBN KiTa","https://investor.id/macroeconomy/465679/penerimaan-pajak-masih-kurang-rp-3428-triliun-pemerintah-kejar-target-dalam-sebulan","Rp2.014,9 T; PNBP justru 132,2% dari target"),
    ("mbg_kur","Fiskal & kebijakan","Realisasi MBG (penerima manfaat)","juta orang","Januari 2025 (peluncuran)",0,"November 2026",58.6,1,30.0,"Kementerian Keuangan","sekunder atas APBN KiTa","https://periskop.id/makro/20261214/anggaran-mbg-tembus-rp194-triliun-suahasil-klaim-efisien","MBG Rp194,3 T via 27.485 SPPG; KUR Rp299,2 T (92,06% target), 4,6 juta debitur"),
]

INVESTMENT_SECTORS = [  # Jan-Sep 2026 unless noted, Rp triliun
    ("Transportasi, pergudangan & telekomunikasi (PMA+PMDN)",269.2,17.5),
    ("Hilirisasi mineral",335.1,21.8),
    ("Hilirisasi perkebunan & kehutanan",83.6,5.4),
    ("Hilirisasi migas",54.0,3.5),
    ("Hilirisasi perikanan & kelautan",7.3,0.5),
    ("Industri logam dasar (PMA saja)",216.6,None),
]
INVESTMENT_PROVINCES = [  # PMA Jan-Sep 2026, Rp triliun
    ("Jawa Barat (PMA)",139.2),("Sulawesi Tengah (PMA)",110.0),("Maluku Utara (PMA)",91.9),
    ("DKI Jakarta (PMA)",89.1),("Kalimantan Barat (PMA)",42.7),
    ("DKI Jakarta (PMDN)",160.1),("Jawa Barat (PMDN)",89.9),("Jawa Timur (PMDN)",74.3),
    ("Banten (PMDN)",61.1),("Kalimantan Timur (PMDN)",42.6),
]
PHK_PROVINCES = [
    ("Jawa Barat",16764),("Banten",10197),("Jawa Tengah",7760),("Jawa Timur",7054),
    ("DKI Jakarta",6226),("Kalimantan Timur",4561),("Sumatera Utara",3891),
    ("Kalimantan Selatan",3723),("Sulawesi Tengah",3101),("Sulawesi Selatan",2997),
]
TRADE_PARTNERS = [  # Jan-Okt 2026, US$ miliar; + surplus, - defisit
    ("Amerika Serikat",15.95),("India",11.98),("Filipina",7.18),("China",-23.65),
]
FISCAL = [  # komponen, target APBN 2026, realisasi Jan-Nov 2026 (Rp T)
    ("Pendapatan negara",3153.6,2919.0),("Penerimaan perpajakan",2693.7,2309.5),
    ("Penerimaan pajak",2357.7,2014.9),("PNBP",459.2,607.1),
    ("Belanja negara",3842.7,3383.7),("Belanja pemerintah pusat",3149.7,2674.0),
    ("Belanja K/L",1510.5,1442.9),("Transfer ke daerah",693.0,709.7),
    ("Defisit",689.1,464.7),("Subsidi+kompensasi (realisasi)",None,475.3),
    ("MBG (realisasi)",None,194.3),("KUR tersalur (target 325)",325.0,299.2),
]
TIMELINE = [
    ("2024-10-20","Pelantikan Presiden Prabowo Subianto","terimplementasi","https://media.kemenkeu.go.id/getmedia/d7a67417-0b36-4de6-8269-705b2a9c51cd/Newsletter-APBNKITA-Jan-2026?ext=.pdf"),
    ("2025-01-01","PPN 12% terbatas barang mewah","terimplementasi","https://media.kemenkeu.go.id/getmedia/d7a67417-0b36-4de6-8269-705b2a9c51cd/Newsletter-APBNKITA-Jan-2026?ext=.pdf"),
    ("2025-01-06","Peluncuran Makan Bergizi Gratis (MBG)","terimplementasi","https://media.kemenkeu.go.id/getmedia/d7a67417-0b36-4de6-8269-705b2a9c51cd/Newsletter-APBNKITA-Jan-2026?ext=.pdf"),
    ("2025-01-22","Inpres 1/2025 efisiensi belanja APBN","terimplementasi","https://media.kemenkeu.go.id/getmedia/d7a67417-0b36-4de6-8269-705b2a9c51cd/Newsletter-APBNKITA-Jan-2026?ext=.pdf"),
    ("2025-02-24","Pembentukan Danantara (UU 1/2025 BUMN)","terimplementasi","https://media.kemenkeu.go.id/getmedia/d7a67417-0b36-4de6-8269-705b2a9c51cd/Newsletter-APBNKITA-Jan-2026?ext=.pdf"),
    ("2025-04-02","AS umumkan tarif resiprokal (Liberation Day)","eksternal","https://ekon.go.id/publikasi/detail/7308/indonesia-dan-amerika-serikat-tandatangani-amendemen-perjanjian-perdagangan-perkuat-kepastian-pasar-bagi-ekspor-indonesia"),
    ("2026-02-19","Penandatanganan ART Indonesia-AS (tarif 19%)","ditandatangani","https://ekon.go.id/publikasi/detail/7308/indonesia-dan-amerika-serikat-tandatangani-amendemen-perjanjian-perdagangan-perkuat-kepastian-pasar-bagi-ekspor-indonesia"),
    ("2026-03-11","USTR mulai investigasi Section 301","eksternal","https://ekon.go.id/publikasi/detail/7308/indonesia-dan-amerika-serikat-tandatangani-amendemen-perjanjian-perdagangan-perkuat-kepastian-pasar-bagi-ekspor-indonesia"),
    ("2026-11-25","USTR usulkan tarif Section 301 hingga 18%","usulan, belum final","https://ekon.go.id/publikasi/detail/7308/indonesia-dan-amerika-serikat-tandatangani-amendemen-perjanjian-perdagangan-perkuat-kepastian-pasar-bagi-ekspor-indonesia"),
    ("2026-12-15","Amendemen ART ditandatangani di Miami","ditandatangani","https://ekon.go.id/publikasi/detail/7308/indonesia-dan-amerika-serikat-tandatangani-amendemen-perjanjian-perdagangan-perkuat-kepastian-pasar-bagi-ekspor-indonesia"),
    ("2026-12-16","BI-Rate naik ke 6,25% (kenaikan ke-5 di 2026)","terimplementasi","https://www.bareksa.com/berita/saham/2026-12-16/bi-rate-naik-ke-625-ini-dampaknya-ke-reksadana-sbn-dan-emas/amp"),
]

def write(name, header, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print(name, len(rows))

if __name__ == "__main__":
    write("indicators.csv",
          ["indicator_id","pillar","indicator","unit","baseline_period","baseline","latest_period","latest",
           "direction","scale","publisher","source_type","source_url","access_date","note"],
          [(*r[:13], ACCESS, r[13]) for r in INDICATORS])
    write("investment_sectors.csv", ["sector","rp_triliun","share_pct"], INVESTMENT_SECTORS)
    write("investment_provinces.csv", ["province_source","rp_triliun"], INVESTMENT_PROVINCES)
    write("phk_provinces.csv", ["province","workers"], PHK_PROVINCES)
    write("trade_partners.csv", ["partner","balance_usd_bn"], TRADE_PARTNERS)
    write("fiscal.csv", ["component","target_rp_t","realised_jan_nov_2026_rp_t"], FISCAL)
    write("timeline.csv", ["date","event","status","source_url"], TIMELINE)
