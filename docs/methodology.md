# Metodologi

## Indeks komposit
Skor indikator = arah × (terbaru − baseline) / skala, dibatasi [−2, 2]. Arah +1 berarti kenaikan membaik (PDB, PMI), −1 berarti kenaikan memburuk (inflasi, kurs, BI-Rate, TPT, PHK, defisit). Skala adalah perubahan yang dianggap setara 1 poin dan diterbitkan di `data/manual/indicators.csv`. Skor pilar = rata-rata indikator pilar. Indeks = 100 + 5 × Σ(bobot pilar × skor pilar). Bobot: Pertumbuhan 25%, Investasi 20%, Konsumen & kerja 25%, Pembiayaan & eksternal 20%, Fiskal 10%. Sensitivitas bobot sama menghasilkan 101,0 vs 101,2 utama.

## Aturan data hilang
Indikator tanpa baseline sebanding (penerimaan pajak, realisasi investasi vs target) ditampilkan di scorecard tetapi dikeluarkan dari indeks. Tidak ada interpolasi.

## Peringatan
PHK JKP (2025+) tidak sebanding penuh dengan laporan dinas (2024); 6 bulan terakhir dinamis. Realisasi BKPM ≠ FDI neraca pembayaran. Target/outlook/realisasi dibedakan. Angka sekunder atas rilis resmi ditandai di `source_type`.
