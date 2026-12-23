# Analisis Data · KIS ANAVA #21

Notebook dan skrip untuk konsep *"Mereka Tidak Tertinggal, Kita yang Terlambat Melindungi"* (subtema Digital Transformation).

## Isi folder
```
analysis/
├── notebooks/01_analisis_lansia_penipuan_ai.ipynb   ← analisis utama (sudah dieksekusi, output tersimpan)
├── notebooks/02_perbandingan_metode_klastering.ipynb ← 9 metode klastering × 5 ruang fitur, uji stabilitas
├── notebooks/03_forecasting_internet_2045.ipynb      ← proyeksi akses internet 2026–2045 (nasional, kota/desa, provinsi, lansia)
├── notebooks/04_forecast_risiko_penipuan_lansia.ipynb ← risiko lansia korban 2018–2045: split latih/val/uji, model struktural, 3 skenario
├── figures/fig01…fig15_*.png                        ← grafik siap pakai (200 dpi)
├── exports/CLAIMS_REGISTER.md                       ← semua angka untuk poster + metode + sumber
├── exports/matriks_bukti_solusi.csv                 ← temuan → aktor → solusi → indikator
├── data/raw/            (PDF/CSV asli + MANIFEST.csv berisi URL & SHA-256)
├── data/interim/text/   (teks hasil ekstraksi PDF)
├── data/processed/      (CSV bersih siap analisis)
├── scripts/             (download, parse, compile, fetch_trends, build_notebook)
├── DATASETS.md          ← dokumentasi lengkap dataset & keterbatasan
└── requirements.txt
```

## Menjalankan ulang dari nol
```bash
cd analysis
```
```bash
python3 -m venv --system-site-packages .venv && .venv/bin/pip install -r requirements.txt
```
```bash
.venv/bin/python -m ipykernel install --user --name anava-kis
```
Data mentah sudah ada di `data/raw/`. Untuk mengunduh ulang satu file, pakai `scripts/download.py <url> <tujuan> "<keterangan>" [--bps-page]`. Urutan pengolahan:
```bash
for y in 2021 2022 2023 2024 2025; do .venv/bin/python -P scripts/pdf2txt.py data/raw/bps/statistik_penduduk_lansia_$y.pdf data/interim/text/lansia_$y.txt; done
```
```bash
.venv/bin/python -P scripts/pdf2txt.py data/raw/bps/statistik_telekomunikasi_2025.pdf data/interim/text/telekom_2025.txt
```
```bash
.venv/bin/python -P scripts/parse_bps_lansia.py && .venv/bin/python -P scripts/compile_reported_figures.py
```
```bash
.venv/bin/python -P scripts/build_notebook_clustering.py
```
```bash
.venv/bin/python -P scripts/build_notebook.py && cd notebooks && ../.venv/bin/python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=anava-kis 01_analisis_lansia_penipuan_ai.ipynb
```
`scripts/fetch_trends.py` mengambil ulang Google Trends. Hasilnya bisa sedikit berbeda karena Google melakukan *sampling*.

## Metode yang dipakai
| Pertanyaan | Metode |
|---|---|
| Tren akses internet lansia (nasional & 32 provinsi) | Mann–Kendall, Theil–Sen, CAGR |
| Apakah provinsi tertinggal mengejar? | Konvergensi β (OLS) dan σ (koefisien variasi) |
| Ketimpangan di dalam lansia | Rasio & selisih menurut umur, jenis kelamin, disabilitas, pengeluaran |
| Akses vs pemahaman keuangan | Selisih inklusi–literasi SNLIK per kelompok umur, hanya antar-metode setara |
| Provinsi prioritas | Indeks komposit IKDL = √(Paparan × Kerentanan); sensitivitas bobot (aritmetik/PCA/entropi); Monte Carlo 5.000× atas RSE |
| Tipologi & pola spasial | Moran's I global (KNN k=4, 9.999 permutasi), LISA; notebook 02: K-Means, Agglomerative, GMM, Spectral, BIRCH, DBSCAN, HDBSCAN, OPTICS (235 konfigurasi), outlier LOF, silhouette/Davies–Bouldin/Calinski–Harabasz, bootstrap ARI. Terpilih: K-Means k=3 di ruang Paparan–Kerentanan (silhouette 0,525; ARI 0,96) |
| Tren minat konten AI | Mann–Kendall Hamed–Rao, Sen slope, uji titik perubahan Pettitt |
| Preferensi fitur anti-penipuan per generasi | Uji tren Cochran–Armitage (n diaproksimasi) |
| Risiko lansia korban 2024–2045 | Model struktural y = konvensional (peluruhan) + β·paparan·ancaman AI; WLS; split latih 2018–2023/val 2024/uji 2025; bootstrap 3.000×; skenario perlindungan S1–S3; sensitivitas Tmax |
| Forecasting 2026–2045 | Ensemble logistik + Gompertz berbatas atas K 92–99; backtest 32 provinsi (horizon 1–2); Monte Carlo 5.000× (parameter t-multivariat, skenario K, pilihan model, common random numbers); laju median untuk provinsi pemekaran |

Setelah notebook 01, jalankan juga `02_perbandingan_metode_klastering.ipynb` (menambah bagian klastering ke CLAIMS_REGISTER), lalu `03_forecasting_internet_2045.ipynb` (`scripts/build_notebook_forecast.py`), lalu `scripts/build_preview.py` untuk halaman preview.
