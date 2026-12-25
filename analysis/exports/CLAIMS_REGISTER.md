# Claims Register · KIS ANAVA #21

Dihasilkan otomatis oleh `notebooks/01_analisis_lansia_penipuan_ai.ipynb`. Status sumber: lihat `DATASETS.md` (primer-unduhan vs sekunder-media).

| ID | Klaim | Nilai | Metode | Sumber |
|---|---|---|---|---|
| C01 | Lansia 60+ yang mengakses internet 2021→2025 | 14.10% → 34.13% (2.42×) | Susenas Maret | BPS Statistik Lansia 2021–2025 |
| C02 | Pertumbuhan majemuk tahunan (CAGR) akses internet lansia 2021–2025 | 24.7%/tahun | CAGR | BPS Statistik Lansia 2021–2025 |
| C03 | Tren akses internet lansia (Mann–Kendall, n=5) | S=10.0, p=0.027; Sen slope 4.64 pp/tahun | Mann–Kendall + Theil–Sen | BPS Statistik Lansia 2021–2025 |
| C04 | Lonjakan tahunan terbesar | +7.71 pp (2024→2025) | selisih tahunan | BPS Statistik Lansia |
| C05 | Rasio akses internet lansia terhadap penduduk 5+, 2022→2025 | 0.29 → 0.44 | rasio | BPS Lansia + Statistik Telekomunikasi 2025 |
| C06 | Selisih akses lansia vs penduduk 5+, 2022→2025 | 47.1 → 43.5 poin | selisih | BPS Lansia + Statistik Telekomunikasi 2025 |
| C07 | Provinsi (batas tetap) dengan tren naik signifikan (MK p<0,05) | 30 dari 32 | Mann–Kendall per provinsi | BPS Statistik Lansia 2021–2025 |
| C08 | Laju tercepat (Theil–Sen) | Kepulauan Riau 8.2 pp/thn, Kalimantan Tengah 7.4 pp/thn, Kalimantan Timur 7.2 pp/thn | Theil–Sen | BPS Statistik Lansia 2021–2025 |
| C09 | Konvergensi β akses internet lansia antarprovinsi | β=-0.119 (p=0.0000), R²=0.80 | OLS pertumbuhan log ~ log awal | BPS Statistik Lansia 2021–2025 |
| C10 | Konvergensi σ (koefisien variasi antarprovinsi) | 0.65 (2021) → 0.32 (2025) | CV | BPS Statistik Lansia 2021–2025 |
| C11 | Lansia pengguna HP vs pengguna internet (2025) | 52.23% vs 34.13% → 18.1 pp memakai HP tanpa internet | selisih | BPS Statistik Lansia 2025 Tabel 3.4 |
| C12 | Rasio akses internet lansia 20% teratas vs 40% terbawah | 65.99% vs 18.03% (3.7×) | rasio | BPS Statistik Lansia 2025 Tabel 3.4 |
| C13 | Akses internet lansia muda 60–69 vs lansia tua 80+ | 41.45% vs 12.17% | perbandingan | BPS Statistik Lansia 2025 Tabel 3.4 |
| C14 | Lansia yang memiliki rekening tabungan (2025) | 34.98% | Susenas | BPS Statistik Lansia 2025 Tabel 6.3 |
| C15 | Usia 51–79: inklusi vs literasi keuangan (2026) | 90.51% vs 60.01% → selisih 30.50 poin | selisih | SNLIK 2026 (SPB 152) |
| C16 | Selisih inklusi–literasi 51–79 dibanding 26–35 (2026) | 30.50 vs 17.57 poin (1.74×) | rasio selisih | SNLIK 2026 |
| C17 | Literasi 51–79 relatif terhadap nasional (2026) | 0.863× (selisih 9.56 poin) | rasio | SNLIK 2026 |
| C18 | Perubahan 51–79, metode keberlanjutan 2024→2025 | literasi +2.04 pp, inklusi +3.35 pp (akses naik lebih cepat dari pemahaman) | selisih metode setara | SNLIK 2024, 2025 |
| C19 | Perubahan 51–79, metode DNKI 2025→2026 | literasi +4.98 pp, inklusi +0.81 pp (selisih mulai menyempit) | selisih metode setara | SNLIK 2025, 2026 |
| C20 | 10 provinsi IKDL tertinggi (paparan × kerentanan lansia) | DI Yogyakarta, Kepulauan Riau, Kalimantan Selatan, Kalimantan Timur, Sulawesi Tenggara, Sumatera Barat, Nusa Tenggara Barat, Kalimantan Tengah, Jawa Barat, Kalimantan Utara | indeks komposit geometrik | BPS Statistik Lansia 2025 |
| C21 | Ketahanan peringkat terhadap bobot alternatif | Spearman 0.79–0.93; irisan top-10 6–8/10 | aritmetik, PCA, entropi | BPS Statistik Lansia 2025 |
| C22 | Provinsi yang ≥90% simulasi tetap di top-10 | DI Yogyakarta, Kalimantan Selatan, Kalimantan Tengah, Kalimantan Timur, Kepulauan Riau, Nusa Tenggara Barat, Sulawesi Tenggara, Sumatera Barat | Monte Carlo 5.000× (RSE internet) | BPS Statistik Lansia 2025 Tabel 3.13 |
| C23 | Tipologi provinsi (K-Means) | k=4 (silhouette 0.257; semua k 2–6 di 0.24–0.27 → struktur klaster lemah, tipologi hanya deskriptif) | K-Means + silhouette + aturan parsimoni | BPS Statistik Lansia 2025 |
| C24 | Autokorelasi spasial IKDL (Moran's I, KNN k=4) | I=0.099, E[I]=-0.027, p(perm)=0.0720 | Moran's I + 9.999 permutasi | BPS 2025 + GeoJSON 38 provinsi |
| C25 | Hot spot lokal (LISA High-High, p<0,05) | tidak ada | Local Moran 2.999 permutasi | BPS 2025 + GeoJSON |
| C26-video AI | Google Trends 'video AI': tren & titik perubahan | increasing, p=0.00013; changepoint 2023-12 (rerata 3.9→60.4) | MK Hamed–Rao + Pettitt | Google Trends ID 2021-01–2026-11 |
| C26-suara AI | Google Trends 'suara AI': tren & titik perubahan | increasing, p=3.8e-06; changepoint 2024-04 (rerata 1.3→7.2) | MK Hamed–Rao + Pettitt | Google Trends ID 2021-01–2026-11 |
| C26-deepfake | Google Trends 'deepfake': tren & titik perubahan | increasing, p=2.7e-05; changepoint 2024-03 (rerata 2.4→4.9) | MK Hamed–Rao + Pettitt | Google Trends ID 2021-01–2026-11 |
| C26-video palsu | Google Trends 'video palsu': tren & titik perubahan | no trend, p=0.7; changepoint 2025-10 (rerata 7.7→10.6) | MK Hamed–Rao + Pettitt | Google Trends ID 2021-01–2026-11 |
| C27 | Laju laporan penipuan ke IASC | ≈1,088/hari (14 Jan–30 Nov 2026); ≈1,305/hari (Nov 2026) | selisih kumulatif / hari | Kontan, Tirto, MediaKompeten, Koran Manado (sekunder) |
| C28 | Porsi laporan terindikasi AI di IASC (s.d. Jun 2026) | 1,379 dari ≈610,139 (0.23%) | interpolasi linear penyebut | Kontan Agu 2026 (sekunder) |
| C29 | Dana korban yang sudah dikembalikan dari dana diblokir | 210.89/950.98 Rp miliar = 22.2% | rasio | Bisnis, Maklumat Des 2026 (sekunder) |
| C30 | Rekening diblokir dari rekening terverifikasi | 50.0% | rasio | MediaKompeten, Bisnis (sekunder) |
| C31 | Corong GASA 2026: terpapar → rugi → melapor | 70% → 10% → 3% korban melapor | survei n=1.160 (estimasi) | GASA 2026 via media (sekunder) |
| C32 | Gradien naik: generasi lebih tua lebih sering memilih fitur anti-penipuan sebagai terpenting (APJII 2026); belum signifikan pada α=5% | Gen Z 23.2% → Pre Boomer 28.9%; Cochran–Armitage z=1.76, p=0.079 (n per generasi diaproksimasi) | Cochran–Armitage trend test | APJII 2026 hlm 10, 24, 44 |
| C33 | Responden APJII yang mengalami penipuan online (laporan diri) | 22.1% (2025) → 13.6% (2026); 'tidak tahu/tidak pernah' 41,4% → 63,3% | deskriptif (perubahan bisa karena kuesioner) | APJII 2026 hlm 37 |
| C34 | Minat 'penipuan online' (GT) vs akses internet lansia per provinsi | rho=0.37, p=0.035, n=32 | Spearman (eksploratif) | Google Trends + BPS 2025 |
| C35 | Perkiraan kasar jumlah lansia online & pengguna HP | ≈11.7 juta online; ≈17.9 juta memakai HP (dari ≈34.3 juta lansia) | perkalian proporsi (asumsi populasi APJII 2026) | BPS 2025 + APJII 2026 |


## Klastering (notebook 02)

| ID | Klaim | Nilai | Metode | Sumber |
|---|---|---|---|---|
| K01 | Provinsi outlier menurut LOF (skor >1,5) | Papua, DKI Jakarta, Papua Selatan, Papua Tengah, Papua Pegunungan | Local Outlier Factor k=5 | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K02 | Konfigurasi klastering valid yang diuji | 235 unik (9 metode × 5 ruang fitur × 2 skenario) | grid search | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K03 | Silhouette terbaik tanpa membuang outlier (skenario A) | 0.485 · Agglomerative-complete k=2 di ruang ES2 | grid search | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K04b | Silhouette tertinggi yang lolos kriteria | 0.539 · GMM-diag k=4 · ruang pca2 (ARI 0.76) | grid search + bootstrap | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K04 | Metode klastering terpilih (lolos silhouette ≥0,51 & ARI ≥0,75; paling stabil di antara yang setara) | KMeans k=3 · ruang ES2 · B: tanpa outlier · silhouette 0.525, DB 0.62, ARI 0.96, k=3 | grid search + bootstrap 200× | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K05-Khusus: akses sangat rendah | Tipologi Khusus: akses sangat rendah (n=3) | E=0.18, S=0.56, internet 22.2%, tinggal sendiri 6.1% · Papua Selatan, Papua Tengah, Papua Pegunungan | profil rata-rata klaster | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K05-Khusus: paparan sangat tinggi | Tipologi Khusus: paparan sangat tinggi (n=2) | E=0.84, S=0.26, internet 55.5%, tinggal sendiri 3.5% · Papua, DKI Jakarta | profil rata-rata klaster | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K05-T1 | Tipologi T1 (n=17) | E=0.36, S=0.49, internet 30.3%, tinggal sendiri 3.4% · Jawa Barat, Aceh, Sulawesi Selatan, Lampung, Nusa Tenggara Timur, Kep. Bangka Belitung, Gorontalo, Bengkulu, Bali, Kalimantan Barat, Sulawesi Barat, Jambi, Banten, Sulawesi Utara, Sumatera Selatan, Sulawesi Tengah, Maluku Utara | profil rata-rata klaster | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K05-T2 | Tipologi T2 (n=11) | E=0.57, S=0.44, internet 41.0%, tinggal sendiri 3.7% · Kepulauan Riau, Kalimantan Timur, Sulawesi Tenggara, Sumatera Barat, Kalimantan Tengah, Kalimantan Utara, Sumatera Utara, Papua Barat Daya, Riau, Papua Barat, Maluku | profil rata-rata klaster | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |
| K05-T3 | Tipologi T3 (n=5) | E=0.33, S=0.74, internet 30.5%, tinggal sendiri 7.8% · DI Yogyakarta, Kalimantan Selatan, Nusa Tenggara Barat, Jawa Tengah, Jawa Timur | profil rata-rata klaster | BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv) |


## Forecasting (notebook 03)

| ID | Klaim | Nilai | Metode | Sumber |
|---|---|---|---|---|
| F01 | Backtest 32 provinsi berbatas tetap, horizon 1 (latih 2022–2024, tebak 2025) | semua model setara: MAE 2.02–2.59 poin, RMSE 2.58–3.02; MAE terkecil drift, RMSE terkecil drift | backtest out-of-sample | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F02 | Backtest horizon 2 (latih 2022–2023, tebak 2025) | MAE 3.11–3.60 poin; semua model menebak terlalu rendah (bias -2.26 s.d. -3.50) karena lonjakan 2025, sehingga proyeksi cenderung konservatif | backtest out-of-sample | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F14 | Kenapa tidak pakai garis lurus untuk 2045 | tren linear nasional (3.70 poin/tahun) menembus 100% sekitar 2031, mustahil secara logis | OLS linear 2022–2025 | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F03 | Bobot ensemble dari backtest | logistik 0.52 · Gompertz 0.48 | inverse-MSE pada K=96 | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F04-Nasional | Proyeksi akses internet Nasional (median [80%]) | 2030: 87.8% [85.1–90.1] · 2045: 94.8% [91.9–97.8] | ensemble logistik+Gompertz, Monte Carlo 5.000× | BPS Statistik Telekomunikasi 2025 |
| F04-Perkotaan | Proyeksi akses internet Perkotaan (median [80%]) | 2030: 90.1% [88.1–91.8] · 2045: 95.0% [92.2–97.9] | ensemble logistik+Gompertz, Monte Carlo 5.000× | BPS Statistik Telekomunikasi 2025 |
| F04-Perdesaan | Proyeksi akses internet Perdesaan (median [80%]) | 2030: 84.3% [80.1–87.5] · 2045: 94.5% [91.7–97.6] | ensemble logistik+Gompertz, Monte Carlo 5.000× | BPS Statistik Telekomunikasi 2025 |
| F04-Lansia 60+ | Proyeksi akses internet Lansia 60+ (median [80%]) | 2030: 60.7% [54.4–68.1] · 2045: 92.3% [87.8–96.9] | ensemble logistik+Gompertz, Monte Carlo 5.000× | BPS Statistik Lansia 2021–2025 |
| F05 | Tahun akses internet nasional (5+) menembus 90% | median 2032 (80%: 2030–2036) | Monte Carlo | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F06 | Kesenjangan perkotaan–perdesaan (poin, skenario K & model sama) | 2025: 12.6 → 2030: 5.8 → 2045: 0.3 (80% 2045: -0.3–1.5) | selisih simulasi berpasangan | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F07 | Tahun perdesaan menyamai level perkotaan 2025 (82,7%) | median 2030 (80%: 2029–2032) | Monte Carlo | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F08 | Rasio akses lansia 60+ terhadap penduduk 5+ | 2025: 0.44 → 2035: 0.87 → 2045: 0.99 (80% 2045: 0.93–1.00) | rasio dalam skenario K & model yang sama | BPS Statistik Lansia + Statistik Telekomunikasi |
| F09 | Tahun separuh lansia 60+ online | median 2028 (80%: 2028–2029) | Monte Carlo | BPS Statistik Lansia 2021–2025 |
| F10 | Provinsi ≥90% akses internet (skenario dasar K=96) | 2025: 2 · 2030: 11 · 2045: 38 dari 38 | ensemble per provinsi | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F11 | Provinsi paling rendah pada 2045 (skenario dasar) | Papua Pegunungan ⚠ 92%, Kalimantan Utara 93%, Papua Tengah ⚠ 94%, Jawa Timur 95%, Nusa Tenggara Timur 95% | ensemble per provinsi; ⚠ = 2 titik data (pemekaran), memakai laju median 32 provinsi | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F15 | Provinsi Papua (2 titik karena pemekaran): proyeksi 2045 laju median vs laju sendiri | Papua Pegunungan 92% vs 96%; Papua Tengah 94% vs 89%; Papua Selatan 95% vs 76%; Papua 95% vs 91%; Papua Barat 96% vs 96%; Papua Barat Daya 96% vs 96% | pooling laju median 32 provinsi vs ekstrapolasi 2 titik | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F12 | Ketimpangan antarprovinsi (koefisien variasi) | 0.193 (2025) → 0.008 (2045) | CV proyeksi dasar | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F16 | Catatan konvergensi 2045 | CV antarprovinsi turun ke 0.008 sebagian karena semua provinsi diberi batas atas K yang sama; urutan 2030 (n≥90% = 11) lebih informatif daripada angka 2045 | keterbatasan model | BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10) |
| F13 | Sensitivitas: proyeksi lansia 2045 bila K = 92 vs 99 | 89.4% vs 95.6% | ensemble deterministik per K | BPS Statistik Lansia 2021–2025 |
| F17 | Uji asumsi model lansia, K=96 (logistik / Gompertz) | p kemiringan 0,0009 / 0,0011 · p linearitas 0,898 / 0,683 · Shapiro–Wilk 0,909 / 0,332 · Durbin–Watson 0,971 / 0,908 · Breusch–Pagan 0,789 / 0,384; n=5, daya uji rendah (Shapiro 17%) | OLS pada skala transformasi; p DW dan BP dari simulasi | BPS Statistik Lansia 2021–2025 |
| F18 | Akurasi tebakan 1–2 tahun akses lansia, 32 provinsi | kurva-S MAE 2,91, RMSE 3,65 poin; linier 3,43 / 4,18; naif 8,38 / 9,31 (96 tebakan per model) | backtest urut waktu | BPS Statistik Lansia 2021–2025 |
| F19 | Pemeriksaan overfit dan cakupan rentang, lansia | RMSE latih/uji nasional: kurva-S 0,66/1,79, linier 0,47/2,39; rentang 80% memuat nilai 2025 di 78% provinsi | latih vs uji; cakupan empiris | BPS Statistik Lansia 2021–2025 |

## Risiko penipuan lansia (notebook 04)

| ID | Klaim | Nilai | Metode | Sumber |
|---|---|---|---|---|
| R01 | Lansia korban kejahatan 2018→2024→2025 | 1.31% → 0.47% → 0.79% (lonjakan +0.32 poin, z≈6.1) | Susenas; uji beda dua proporsi (SE 2024 diaproksimasi) | BPS Statistik Lansia 2021–2025, Gambar 6.10 edisi 2022 |
| R02 | Korelasi Spearman target vs faktor (2021–2025, n=5; deskriptif) | paparan lansia -0.16, paparan penduduk -0.16, ancaman AI 0.00 | Spearman, n=5 | BPS + Google Trends |
| R03 | Validasi 2024 (latih 2018–2023): model terbaik | M0 naif (galat +0.000 poin) | split temporal | BPS + Google Trends |
| R04 | Uji 2025: tidak ada model yang dilatih ≤2023 menangkap lonjakan | galat terkecil 0.32 poin dari aktual 0.79 (model struktural B 0.35) | split temporal | BPS + Google Trends |
| R05 | Uji 2025 dengan latih ≤2024 (rolling origin) | terbaik M3 struktural A (lansia) (tebakan 0.50 vs aktual 0.79); peluruhan murni menebak 0.33 | rolling origin | BPS + Google Trends |
| R06 | Dekomposisi 2025: komponen konvensional vs digital | konvensional ≈0.23%, digital ≈0.56% (71% dari total); 2022: digital ≈0.00% | model struktural (paparan × ancaman AI) | BPS + Google Trends |
| R07 | Nowcast 2026 (uji nanti saat BPS Lansia 2026 terbit) | 0.81% (80%: 0.74–0.87) | model struktural + Trends 2026 + proyeksi paparan 2026 | BPS + Google Trends |
| R09 | Sensitivitas S1 terhadap batas ancaman AI (Tmax = 1,5 / 2 / 3 × level 2025) | Tmax 1.5: 2045 2.22% · Tmax 2.0: 2045 2.88% · Tmax 3.0: 2045 4.21%; rentang bootstrap hanya memuat ketidakpastian parameter, asumsi skenario lebih menentukan | skenario deterministik | model struktural |
| R08-S1 | Skenario S1 tanpa perlindungan baru: % lansia korban (median [80%]) | 2030: 1.77 [1.60–1.94] · 2035: 2.49 · 2045: 2.88 [2.57–3.17] · puncak 2045 (2.88) | model struktural + skenario komponen, bootstrap 3.000× | BPS + Google Trends + OJK SNLIK + proyeksi notebook 03 |
| R08-S2 | Skenario S2 perlindungan bertahap: % lansia korban (median [80%]) | 2030: 1.11 [1.02–1.20] · 2035: 0.69 · 2045: 0.48 [0.46–0.50] · puncak 2029 (1.11) | model struktural + skenario komponen, bootstrap 3.000× | BPS + Google Trends + OJK SNLIK + proyeksi notebook 03 |
| R08-S3 | Skenario S3 intervensi kuat: % lansia korban (median [80%]) | 2030: 0.67 [0.63–0.71] · 2035: 0.37 · 2045: 0.39 [0.38–0.41] · puncak 2027 (0.88) | model struktural + skenario komponen, bootstrap 3.000× | BPS + Google Trends + OJK SNLIK + proyeksi notebook 03 |
