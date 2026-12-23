# Anava 2026 · Universitas Gadjah Mada · KIS
**Tema:** Indonesia in Data: Towards Inclusive and Sustainable National Development
**Subtema:** Digital Transformation
**Judul:** Mereka Tidak Tertinggal, Kita yang Terlambat Melindungi
**Subjudul:** Melindungi Lansia dari Penipuan Video dan Suara Palsu Buatan AI

> Disusun mengikuti format tab "Anava 2026" di cheatsheet tim. Semua angka berasal dari `analysis/exports/CLAIMS_REGISTER.md` (ID klaim ditulis dalam kurung siku). Angka bertanda † berstatus **sekunder-media** dan harus dicocokkan ke rilis resmi sebelum dicetak.

## Research Questions
- Seberapa cepat lansia masuk dunia digital, dan apakah ketertinggalannya dari penduduk umum menyempit?
- Siapa di antara lansia yang paling terhubung, dan apakah pemahaman keuangannya ikut naik?
- Di provinsi mana lansia paling terpapar sekaligus paling rentan?
- Seberapa nyata ancaman konten AI dan penipuan digital, dan apa yang tidak tercatat?
- Solusi apa yang paling didukung data, untuk siapa, dan bagaimana mengukurnya?

## Bagian Infografis
- Header: 15%
- Latar Belakang: 20%
- Pembahasan: 25% (9% + 9% + 7%)
- Solusi dan Kesimpulan: 40%

> Proporsi ini menggantikan 4 zona di Rangkuman Final Konsep. Ukur ulang setelah template panitia diunduh.

---

## Bagian I (Header: 15%)
**Mereka Tidak Tertinggal, Kita yang Terlambat Melindungi**
- **Prelude:** Dalam empat tahun, jumlah lansia yang online naik 2,4 kali lipat. Mereka tidak tertinggal. Yang tertinggal adalah perlindungan di sekeliling mereka.
- **Data:** BPS Statistik Penduduk Lanjut Usia 2021–2025 [C01].
- **Link:** `analysis/notebooks/01_analisis_lansia_penipuan_ai.ipynb` (RQ1).
- **Visualisasi:** Ilustrasi tangan lansia memegang ponsel. Di layar, panggilan video "cucu" mulai retak menjadi pola piksel. Satu angka besar: **14,10% → 34,13%**.

## Bagian II (Latar Belakang: 20%)
### Mereka Mengejar, dan Makin Cepat
- **Prelude:** Akses internet lansia 60+ naik dari 14,10% (2021) menjadi 34,13% (2025), atau sekitar 24,7% per tahun, dengan lonjakan terbesar +7,71 poin pada 2024–2025. Tren naiknya signifikan di 30 dari 32 provinsi, dan provinsi yang paling tertinggal justru tumbuh paling cepat (konvergensi β = −0,12; p < 0,001; R² = 0,80). Jarak dengan penduduk umum menyempit, dari rasio 0,29 menjadi 0,44.
- **Data:** BPS Statistik Lansia 2021–2025 (Tabel 3.9/3.10/4.8); BPS Statistik Telekomunikasi 2025 Lampiran 10 [C01–C10].
- **Link:** `figures/fig01_tren_internet_lansia_vs_penduduk.png`, `figures/fig02_panel_provinsi_konvergensi.png`.
- **Visualisasi:** Dua garis 2021–2025 (lansia vs penduduk 5+) dengan area jarak yang menyempit, ditambah inset kecil *dumbbell* provinsi.

### Akses Melaju, Pemahaman Tertinggal
- **Prelude:** Hampir semua warga 51–79 tahun sudah memakai produk keuangan (inklusi 90,51%), tetapi hanya 60,01% yang benar-benar memahaminya. Selisih 30,5 poin ini 1,7 kali selisih kelompok 26–35 tahun. Pada metode yang setara 2024→2025, akses naik lebih cepat (+3,35) daripada pemahaman (+2,04). Pada 2025→2026 pemahaman mulai mengejar (+4,98 vs +0,81).
- **Data:** SNLIK 2024, 2025 (dua metode), 2026 (OJK–LPS–BPS) [C15–C19].
- **Link:** `figures/fig04_snlik_literasi_inklusi.png`.
- **Visualisasi:** *Dumbbell* literasi vs inklusi per kelompok umur 2026, dengan baris 51–79 disorot terakota. Catatan kaki menjelaskan definisi umur 51–79 (SNLIK) vs 60+ (BPS).

### Siapa yang Paling Terpapar?
- **Prelude:** 52,23% lansia memakai HP, tetapi baru 34,13% yang memakai internet. Artinya 18 poin lansia tetap bisa dijangkau penipuan **kloning suara** lewat panggilan biasa. Ketimpangannya tajam: lansia 20% terkaya 3,7 kali lebih sering online daripada 40% termiskin, dan lansia 60–69 tahun 3,4 kali dibanding 80+. Diperkirakan sekitar 11,7 juta lansia online dan sekitar 17,9 juta memakai HP.
- **Data:** BPS Statistik Lansia 2025 Tabel 3.4 & 6.3; APJII 2026 (populasi) [C11–C14, C35].
- **Link:** `figures/fig03_disparitas_lansia_2025.png`.
- **Visualisasi:** Batang horizontal tiga warna (HP, internet, rekening) per kelompok umur dan kelompok pengeluaran.

## Bagian III (Pembahasan: 25%)
### Realita yang Direkayasa: Ancaman Naik, Catatannya Tertinggal (9%)
- **Prelude:** Minat publik pada "video AI" melonjak sejak Desember 2023 (rerata indeks 3,9 → 60,4). "Suara AI" (April 2024) dan "deepfake" (Maret 2024) juga naik signifikan. IASC menerima sekitar 1.088–1.305 laporan penipuan per hari†, tetapi hanya 1.379 laporan† (sekitar 0,23%) yang tercatat memakai AI, dengan modus terbanyak deepfake tokoh publik. Karena hanya 3% korban yang melapor†, angka resmi ini adalah **batas bawah**.
- **Data:** Google Trends Indonesia 2021–2026 (MK Hamed–Rao + Pettitt); IASC OJK†; GASA 2026† [C26–C28, C31].
- **Link:** `figures/fig07_google_trends.png`, `figures/fig08_gunung_es_dan_permintaan_fitur.png` (panel kiri).
- **Visualisasi:** Rantai 4 tahap (Akuisisi → Distribusi → Tekanan emosi → Eksekusi), sparkline "video AI/suara AI" dengan titik perubahan, dan blok "gunung es" 70% → 10% → 3%.

### Di Mana Lansia Paling Rentan? (9%)
- **Prelude:** Indeks Kerentanan Digital-Finansial Lansia (paparan × kerentanan) menempatkan **DI Yogyakarta, Kepulauan Riau, Kalimantan Selatan, Kalimantan Timur, Sulawesi Tenggara** di posisi teratas. Delapan provinsi tetap masuk 10 besar di ≥90% dari 5.000 simulasi galat sampling, dan peringkatnya stabil terhadap bobot alternatif (Spearman 0,79–0,93). Risikonya **tidak mengelompok per pulau** (Moran's I = 0,10; p = 0,07), sehingga sasarannya per provinsi, bukan per wilayah.
- **Data:** BPS Statistik Lansia 2025 (Tabel 2.11, 3.7, 3.8, 3.9, 3.13, 6.13, 6.14); GeoJSON 38 provinsi [C20–C25].
- **Link:** `figures/fig05_peta_ikdl_klaster.png`, `figures/fig06_kuadran_paparan_kerentanan.png`; `data/processed/provinsi_2025_master_ikdl.csv`.
- **Visualisasi:** Peta koroplet IKDL dengan label 5 teratas, ditambah inset kuadran paparan vs kerentanan.

### Mereka Sendiri Meminta Perlindungan (7%)
- **Prelude:** Makin tua generasinya, makin sering fitur anti-penipuan dipilih sebagai fitur keamanan terpenting: Gen Z 23,2%, Baby Boomers 26,1%, Pre-Boomers 28,9%. Gradiennya naik, meski belum signifikan pada 5% (p = 0,08). Bersamaan dengan itu, porsi responden yang "tidak tahu/tidak pernah" mengalami kasus keamanan naik dari 41,4% ke 63,3%. Bisa jadi ini tanda penipuan makin sulit dikenali.
- **Data:** APJII 2026 hlm 10, 24, 37, 44 [C32–C33].
- **Link:** `figures/fig08_gunung_es_dan_permintaan_fitur.png` (panel kanan).
- **Visualisasi:** Lima batang per generasi, dua batang terakhir disorot.

## Bagian IV (Solusi dan Kesimpulan: 40%)
### Pertahanan Berlapis: Keluarga di Garda Depan
- **Prelude:** Karena 18 poin lansia hanya memakai HP dan akses keuangan melampaui pemahaman, perlindungan paling dekat adalah keluarga. Jangan mengajari lansia mencari "glitch". Ajarkan satu kebiasaan: *jeda, telepon balik, tanya*.
- **Data:** [C11, C15].
- **Link:** `exports/matriks_bukti_solusi.csv`.
- **Visualisasi:** Kartu keluarga siap di-*screenshot*: Stop–Telepon Balik–Tanya · Safe Word Keluarga · 3 setelan "HP Aman".

### Peta Aksi Sistemik
| Aktor | Aksi | Dasar data | Indikator keberhasilan (usulan tim) |
|---|---|---|---|
| Pemda + Posyandu Lansia + PKK | Simulasi 10–15 menit, mulai di 8 provinsi IKDL paling stabil, prioritas lansia tinggal sendiri | C20–C22 | Cakupan Posyandu di provinsi prioritas |
| OJK & bank | Edukasi risiko di alur pembukaan rekening lansia; Trusted Contact; cooling-off transfer pertama | C15–C19, C29† | Selisih inklusi–literasi 51–79 turun di SNLIK berikutnya |
| Platform & Komdigi | Label/provenance konten AI berbahasa Indonesia; verifikasi pengiklan finansial; mode "HP Aman Lansia" | C26, C32 | Adopsi fitur pengguna 60+ |
| OJK-IASC & Polri | Kanal lapor via telepon dengan operator manusia; blokir lintas bank lebih cepat | C27–C31† | Tingkat lapor korban & rasio pemulihan dana (kini 22,2%†) |

### Kesimpulan
- **Prelude:** Lansia sudah datang ke dunia digital, lebih cepat dari yang kita kira. Transformasi digital yang inklusif berarti perlindungannya harus datang sama cepatnya: dari keluarga, komunitas, platform, dan negara.
- **Data:** ringkasan C01, C15, C20, C31.
- **Link:** `analysis/exports/CLAIMS_REGISTER.md`.
- **Visualisasi:** Footer berisi nomor tim, ikon SDG 10 · 16 · 4 (pertimbangkan mengganti SDG 9, lihat artifact bagian 2.3), dan sitasi: BPS (2021–2025), OJK–BPS SNLIK (2024–2026), APJII (2026), Google Trends (2026), IASC/GASA (2026).

---

## Matriks Penilaian (pemetaan ke rubrik guideline)
| Kriteria | Bobot | Dipenuhi oleh |
|---|---|---|
| Daya tarik & visualisasi | 25% | 8 figur siap pakai; satu grafik per pesan; peta dan kuadran |
| Kebermanfaatan & informasi | 25% | Matriks bukti → aktor → solusi → indikator; daftar provinsi prioritas |
| Kesesuaian tema | 15% | Inklusif (lansia), pembangunan digital nasional, SDG 10/16/4 |
| Analisis data | 15% | Mann–Kendall/Theil–Sen, konvergensi β/σ, indeks komposit + sensitivitas + Monte Carlo, K-Means, Moran's I/LISA, Pettitt, Cochran–Armitage |
| Orisinalitas | 10% | IKDL dan panel provinsi 2021–2025 disusun sendiri dari tabel BPS |
| Deskripsi | 10% | Bagian "proses": sumber → parsing → uji → batasan (lihat `analysis/DATASETS.md`) |

## Babak Final (bahan PPT)
- Slide metode: alur data (unduh → parsing → validasi angka nasional → uji).
- Slide ketahanan: interval peringkat Monte Carlo dan tabel sensitivitas bobot.
- Slide batasan: definisi umur berbeda, metode SNLIK berganti, tidak ada data usia × deepfake, status sekunder angka IASC/GASA.
