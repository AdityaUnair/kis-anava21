# Tabel data dan variabel · Analisis KIS ANAVA #21

Semua variabel dibaca dari file yang diunduh ke `analysis/data/raw/` (lihat `MANIFEST.csv`), lalu diolah menjadi `analysis/data/processed/`. Status: **P** = primer (dibaca langsung dari PDF/CSV resmi), **S** = sekunder (dari pemberitaan media atas rilis resmi).

## 1. Forecasting akses internet 2026–2045 (notebook 03)

| Variabel | Definisi | Satuan | Tahun | Cakupan | Sumber (tabel) | Peran | Status |
|---|---|---|---|---|---|---|---|
| `internet_penduduk_pct` | Penduduk umur 5+ yang mengakses internet dalam 3 bulan terakhir | % | 2022–2025 | Nasional + 38 provinsi | BPS, Statistik Telekomunikasi Indonesia 2025, Lampiran 10 | Target (Y) nasional & provinsi | P |
| `internet_penduduk_kota_pct` | idem, penduduk di daerah perkotaan | % | 2022–2025 | Nasional + 38 provinsi | idem, Lampiran 8 | Target (Y) perkotaan | P |
| `internet_penduduk_desa_pct` | idem, penduduk di daerah perdesaan | % | 2022–2025 | Nasional + 37 provinsi (DKI tidak punya perdesaan) | idem, Lampiran 9 | Target (Y) perdesaan | P |
| `internet_pct` (lansia) | Penduduk umur 60+ yang mengakses internet dalam 3 bulan terakhir | % | 2021–2025 | Nasional | BPS, Statistik Penduduk Lanjut Usia 2021–2025 (Tabel 4.8; 3.10; 3.9) | Target pembanding (di luar PDF Telekomunikasi) | P |
| `tahun` (t) | Tahun pengamatan, dihitung dari tahun awal | tahun | 2022–2045 | – | – | Prediktor (X) satu-satunya | – |
| `K` | Batas atas akses internet (titik jenuh) | % | – | – | Asumsi skenario 92–99 (dasar 96) | Parameter model | Asumsi |

**Variabel turunan yang dihitung dari tabel di atas**

| Variabel | Rumus | Dipakai untuk |
|---|---|---|
| `logit(y/K)` | ln[(y/K) / (1 − y/K)] | Model logistik |
| `−ln(−ln(y/K))` | transformasi Gompertz | Model Gompertz |
| Selisih kota–desa | kota − desa (dalam skenario yang sama) | Klaim F06 |
| Rasio lansia/penduduk | lansia 60+ ÷ penduduk 5+ | Klaim F08 |

**Data yang dipakai untuk melatih dan menguji**

| Kelompok | n | Keterangan |
|---|---|---|
| Provinsi berbatas tetap 2022–2025 | 32 | Dipakai untuk backtest dan laju median |
| Papua, Papua Barat | 2 | Patahan data akibat pemekaran: hanya 2024–2025 + laju median |
| Papua Barat Daya, Papua Selatan, Papua Tengah, Papua Pegunungan | 4 | Provinsi baru, data 2024–2025 + laju median |

## 2. Analisis utama (notebook 01): paparan, kerentanan, ancaman

| Variabel | Definisi | Satuan | Tahun | Cakupan | Sumber (tabel) | Peran | Status |
|---|---|---|---|---|---|---|---|
| `internet_pct` | Lansia 60+ yang mengakses internet | % | 2021–2025 | Nasional + provinsi | BPS Statistik Lansia (4.8; 3.10; 3.9) | Tren, konvergensi β/σ, Paparan (E) | P |
| `internet_lb`, `internet_ub`, `internet_rse` | Selang kepercayaan 95% dan RSE akses internet lansia | %, % | 2025 | 38 provinsi | BPS Statistik Lansia 2025 Tabel 3.13 | Monte Carlo peringkat IKDL | P |
| `hp_pakai_pct` | Lansia yang menggunakan telepon seluler | % | 2025 | 38 provinsi + karakteristik | Tabel 3.8, 3.4 | Paparan (E) | P |
| `rekening_pct` | Lansia yang memiliki rekening tabungan | % | 2025 | 38 provinsi + karakteristik | Tabel 6.14, 6.3 | Paparan (E) | P |
| `rls_lansia_thn` | Rata-rata lama sekolah lansia (dibalik: rendah = rentan) | tahun | 2025 | 38 provinsi | Tabel 3.7 | Kerentanan (S) | P |
| `tinggal_sendiri_pct` | Lansia yang tinggal sendiri | % | 2025 | 38 provinsi | Tabel 2.11 | Kerentanan (S) | P |
| `pengeluaran_40bawah_pct` | Lansia di rumah tangga 40% pengeluaran terbawah | % | 2025 | 38 provinsi | Tabel 6.13 | Kerentanan (S) | P |
| `lansia_pct_penduduk` | Porsi penduduk umur 60+ | % | 2025 | 38 provinsi | Tabel 2.7 | Konteks | P |
| `korban_kejahatan_pct` | Lansia yang pernah menjadi korban kejahatan | % | 2025 | 38 provinsi | Tabel 6.18, 6.24 | **Tidak dipakai** (RSE >25%, bukan khusus penipuan) | P |
| Literasi & inklusi keuangan per umur | Indeks literasi dan inklusi, kelompok 15–17 … 51–79 | % | 2024, 2025, 2026 | Nasional | OJK–BPS SNLIK (siaran pers 2024, SP 69/2025, SPB 152/2026) | Selisih akses vs pemahaman | P |
| Penetrasi & fitur keamanan per generasi | Penetrasi internet, porsi sampel, fitur anti-penipuan terpenting | % | 2026 | Nasional | APJII 2026 hlm 10, 24, 44 | Uji tren Cochran–Armitage | P |
| Kasus keamanan internet | Pernah kena penipuan online, pencurian data, dll. | % | 2025, 2026 | Nasional | APJII 2026 hlm 37 | Deskriptif | P |
| Minat pencarian | "deepfake", "suara AI", "video AI", "penipuan online", "telepon penipuan", "penipuan investasi", "cek fakta", "video palsu" | indeks 0–100 | Jan 2021–Nov 2026 (bulanan) | Indonesia; 34 provinsi (2 istilah) | Google Trends via pytrends | Mann–Kendall Hamed–Rao, uji Pettitt, Spearman | P |
| Laporan & dana IASC | Laporan kumulatif, laporan berbasis AI, rekening diblokir, dana diblokir/dikembalikan | laporan, Rp | 2026 | Nasional | Kontan, Bisnis, MediaKompeten, Maklumat | Gunung es, laju laporan | S |
| Survei GASA | Terpapar 70%, rugi 10%, melapor 3%, via WhatsApp 73% | % | 2025, 2026 | Nasional, n = 1.160 | Bisnis, Katadata | Gunung es | S |
| IMDI | Skor total dan pilar infrastruktur/pemberdayaan | skor 0–100 | 2025 | Nasional | Komdigi, Bisnis | Konteks | S |
| Batas provinsi | Poligon 38 provinsi | geometri | 2024 | 38 provinsi | GeoJSON (GitHub ardian28) | Peta, bobot spasial Moran's I | P |

## 3. Klastering (notebook 02)

| Variabel | Sumber | Keterangan |
|---|---|---|
| 6 indikator IKDL (3 paparan + 3 kerentanan di tabel 2) | BPS Statistik Lansia 2025 | Distandardisasi; ruang fitur std6, robust6, PCA-2/3 |
| `E` (paparan) dan `S` (kerentanan) | Turunan, rata-rata min–maks | Ruang fitur ES2, terpilih untuk tipologi final |
| Skor LOF | Turunan (k = 5) | Deteksi 5 provinsi outlier |

## 4. Forecast risiko ketertipuan lansia 2024–2045 (notebook 04)

| Variabel | Definisi | Satuan | Tahun | Sumber | Peran | Status |
|---|---|---|---|---|---|---|
| `lansia_korban_pct` | Lansia 60+ yang pernah menjadi korban kejahatan atau percobaannya dalam setahun terakhir (pencurian, penganiayaan, pencurian dengan kekerasan, pelecehan seksual, kejahatan lainnya) | % | 2018–2025 | BPS Statistik Lansia: Gambar 6.10 edisi 2022 (2018–2020), Tabel 7.6 (2021), 6.7 (2022), 6.8 (2023–2025) | **Target (Y)**, proksi tingkat ketertipuan | P |
| SE target | Galat baku; 2025 dari Tabel 6.24 (RSE 5,24%), tahun lain diaproksimasi | % | 2018–2025 | idem | Bobot WLS, bootstrap | P / aproksimasi |
| `paparan_lansia` | Lansia 60+ yang mengakses internet | % | 2021–2025 (2018–2020 backcast, 2026 dari proyeksi) | BPS Statistik Lansia | Faktor paparan (model A) | P + model |
| `paparan_penduduk` | Penduduk 5+ yang mengakses internet | % | 2022–2025 (2018–2021 backcast) | BPS Statistik Telekomunikasi 2025, Lampiran 10 | Faktor paparan (model B) | P + model |
| `ancaman_AI` | Rata-rata indeks Google Trends "deepfake", "suara AI", "video AI", masing-masing dibagi nilai 2025 | indeks (2025 = 1) | 2018–2026 | Google Trends | Faktor ancaman | P |
| Literasi keuangan 51–79 | Indeks literasi (metode komprehensif) | % | 2026 = 60,01 | OJK SNLIK 2026 | Faktor kerentanan dalam skenario | P |
| Perlindungan P | Pengali ancaman efektif | 0–1 | 2026–2045 | **Asumsi skenario** (S1 = 1; S2 −5%/tahun; S3 −15%/tahun, lantai 0,25) | Skenario | Asumsi |
| Tmax | Batas kenaikan ancaman AI | × level 2025 | – | **Asumsi** 2 (sensitivitas 1,5 dan 3) | Skenario | Asumsi |

**Split:** latih 2018–2023 · validasi 2024 · uji 2025 · nowcast 2026 (Susenas 2026 belum terbit).
