# Dokumentasi Dataset · Analisis KIS ANAVA #21

> Topik: lansia, transformasi digital, dan penipuan berbasis AI. Semua file mentah diunduh pada 18 Desember 2026 dan tercatat di [`data/raw/MANIFEST.csv`](data/raw/MANIFEST.csv) (URL, waktu unduh, ukuran, SHA-256).

## Status sumber
| Status | Arti | Boleh dipakai di poster? |
|---|---|---|
| **primer-unduhan** | Dibaca langsung dari PDF/CSV resmi yang diunduh ke `data/raw/` | Ya, sitasi ke lembaga + tahun + tabel |
| **sekunder-media** | Angka dari pemberitaan media atas rilis resmi; rilis aslinya **tidak** diunduh | Ya, tapi cek dulu rilis resminya, lalu sitasi lembaga resminya |

---

## A. Dataset mentah (diunduh)

| # | File | Lembaga · Judul | Isi yang dipakai | Cakupan | Status |
|---|---|---|---|---|---|
| 1–5 | `data/raw/bps/statistik_penduduk_lansia_{2021..2025}.pdf` | BPS · *Statistik Penduduk Lanjut Usia* (Susenas Maret) | % lansia 60+ mengakses internet per provinsi (2021: Tabel 4.8; 2022–2023: Tabel 3.10; 2024–2025: Tabel 3.9) | 34 prov (2021–2023), 38 prov (2024–2025) | primer |
| 5 | `statistik_penduduk_lansia_2025.pdf` | idem 2025 | Tabel 2.7 (% lansia), 2.11 (tinggal sendiri), 3.4 (TIK menurut karakteristik), 3.7 (rata-rata lama sekolah), 3.8 (HP), 3.13 (sampling error internet), 6.3 & 6.14 (rekening tabungan), 6.13 (distribusi pengeluaran), 6.8, 6.18, 6.24 (korban kejahatan + RSE) | 38 prov | primer |
| 6 | `data/raw/bps/statistik_telekomunikasi_2025.pdf` | BPS · *Statistik Telekomunikasi Indonesia 2025* | Lampiran 10: % penduduk umur 5+ mengakses internet per provinsi 2022–2025 | 38 prov | primer |
| 7 | `data/raw/ojk/snlik_2024_sp.pdf` | OJK–BPS · Siaran pers SNLIK 2024 | Indeks literasi & inklusi per kelompok umur (metode keberlanjutan) | nasional, n=10.800 | primer |
| 8 | `data/raw/ojk/snlik_2025_sp69.pdf` | OJK–BPS · SP 69 SNLIK 2025 | idem, **dua metode**: keberlanjutan & cakupan DNKI | nasional, n=10.800 | primer |
| 9 | `data/raw/ojk/snlik_2026_spb152.pdf` | OJK–LPS–BPS · SPB 152 SNLIK 2026 | idem, metode komprehensif (setara DNKI) | 38 prov, n=75.000 | primer |
| 10 | `data/raw/ojk/snlik_2025_buku_statistik.pdf` | OJK · Buku Statistik SNLIK 2025 | Diunduh untuk rujukan definisi metode. Lampiran tabelnya **tidak** dipakai karena label parameter tidak terbaca jelas dari teks PDF | – | primer (rujukan) |
| 11 | `data/raw/apjii/apjii_survei_penetrasi_2026.pdf` | APJII · *Survei Penetrasi & Perilaku Penggunaan Internet 2026* | hlm 10 (sampel per generasi), 24 (penetrasi per generasi), 37 (kasus keamanan 2025 vs 2026), 44 (fitur keamanan terpenting per generasi). Dibaca visual dari render halaman | n=8.700, 38 prov | primer |
| 12 | `data/raw/geo/provinsi_38.geojson` | GitHub `ardian28/GeoJson-Indonesia-38-Provinsi` | Batas 38 provinsi (peta, bobot spasial KNN) | 38 prov | primer (data terbuka komunitas) |
| 13–16 | `data/raw/google_trends/*.csv` | Google Trends via `pytrends` | Bulanan Jan 2021–Des 2026: `deepfake`, `suara AI`, `video AI`, `penipuan online`, `telepon penipuan`, `penipuan investasi`, `cek fakta`, `video palsu`. Per provinsi: `deepfake`, `penipuan online` | Indonesia, 34 prov versi Google | primer (indeks relatif) |

### Sumber yang dicoba tapi tidak dipakai
| Sumber | Alasan |
|---|---|
| World Bank WDI API (Findex, internet users) | Diblokir WAF (HTTP 502) saat diakses |
| TurnBackHoax / cekfakta.com (arsip cek fakta) | Diblokir Cloudflare (HTTP 403) untuk akses otomatis |
| HuggingFace `nlp-brin-id/id-hoax-report` | Dataset *gated* (perlu login, HTTP 401) |
| IMDI per provinsi (Buku IMDI 2024) | Tautan PDF di portal IMDI mati (404). IMDI hanya dipakai di level nasional (sekunder) |
| Patroli Siber Polri | Diblokir (403) |

## B. Dataset hasil olahan (`data/processed/`)

| File | Dibuat oleh | Isi |
|---|---|---|
| `bps_lansia_provinsi_long.csv` | `scripts/parse_bps_lansia.py` | Format panjang: `tahun, kode_prov, provinsi, indikator, nilai, flag_hati_hati, sumber_tabel` (1.512 baris) |
| `compiled_snlik_umur.csv` | `scripts/compile_reported_figures.py` | Literasi & inklusi per kelompok umur 2024–2026 + metode + n |
| `compiled_apjii_2026.csv` | idem | Penetrasi, kontribusi, porsi sampel, fitur anti-penipuan per generasi; kasus keamanan 2025 vs 2026 |
| `compiled_bps_lansia_karakteristik_2025.csv` | idem | HP/komputer/internet/rekening/korban per umur, jenis kelamin, disabilitas, pengeluaran |
| `compiled_iasc_gasa_imdi.csv` | idem | Angka IASC (laporan, rekening, dana), GASA 2026, IMDI 2025, dengan URL berita per baris (**sekunder-media**) |
| `provinsi_2025_master_ikdl.csv` | notebook | Tabel master 38 provinsi: IKDL, E, S, peringkat, interval peringkat Monte Carlo, peluang top-10, klaster, semua indikator |
| `tren_internet_lansia_provinsi_2021_2025.csv` | notebook | Mann–Kendall & Theil–Sen per provinsi (32 provinsi batas tetap) |
| `google_trends_uji_tren.csv` | notebook | MK Hamed–Rao, Sen slope, titik perubahan Pettitt per kata kunci |
| `forecast_internet_2026_2045.csv` | notebook 03 | Proyeksi tahunan 2026–2045 (median, p2.5, p10, p90, p97.5) untuk Nasional, Perkotaan, Perdesaan, Lansia 60+ |
| `forecast_internet_provinsi_2045.csv` | notebook 03 | Proyeksi per provinsi 2030/2035/2045, skenario K 92/96/99, tahun mencapai 90% |

### Kamus indikator (`bps_lansia_provinsi_long.csv`)
| Indikator | Definisi (BPS) | Tabel |
|---|---|---|
| `internet_pct` | % lansia 60+ yang mengakses internet dalam 3 bulan terakhir | 3.9 (2024–25), 3.10 (2022–23), 4.8 (2021) |
| `internet_kota_pct`, `internet_desa_pct`, `internet_lk_pct`, `internet_pr_pct` | idem menurut perkotaan/perdesaan/laki-laki/perempuan | idem (2022–2025) |
| `internet_lb`, `internet_ub`, `internet_rse` | Batas bawah/atas selang kepercayaan 95% & RSE (%) | 3.13 (2025) |
| `hp_pakai_pct` | % lansia yang menggunakan telepon seluler | 3.8 (2025), 4.8 (2021) |
| `rekening_pct`, `rekening_kota_pct`, `rekening_desa_pct` | % lansia yang memiliki rekening tabungan di lembaga keuangan | 6.14 (2025) |
| `lansia_pct_penduduk` | % penduduk berumur 60+ | 2.7 (2025) |
| `tinggal_sendiri_pct`, `tinggal_pasangan_pct` | % lansia menurut status tinggal | 2.11 (2025) |
| `rls_lansia_thn` | Rata-rata lama sekolah lansia (tahun) | 3.7 (2025) |
| `pengeluaran_40bawah_pct` | % lansia di rumah tangga 40% pengeluaran per kapita terbawah | 6.13 (2025) |
| `korban_kejahatan_pct`, `korban_kejahatan_rse` | % lansia yang pernah menjadi korban kejahatan (setahun terakhir) & RSE | 6.18, 6.24 (2025) |
| `internet_penduduk_pct` | % penduduk umur 5+ yang mengakses internet | Lampiran 10 Statistik Telekomunikasi 2025 |
| `internet_penduduk_kota_pct`, `internet_penduduk_desa_pct` | idem di perkotaan / perdesaan, 2022–2025 | Lampiran 8, 9 Statistik Telekomunikasi 2025 |

**Aturan parsing.** Desimal BPS memakai koma dengan 2 digit. Angka dengan 3 digit desimal (mis. `0,481`) dibaca sebagai 0,48 + superskrip ¹ ("perlu kehati-hatian"), lalu disimpan di `flag_hati_hati = 1` (23 nilai). `NA`, `–`, dan `...` dibaca sebagai kosong. Hasil parsing dicek terhadap angka nasional yang tertulis di teks BPS (34,13%; 52,23%; 34,98%).

## C. Catatan metodologi & keterbatasan
1. **Batas wilayah.** Papua dimekarkan pada 2022. Panel 2021–2025 hanya memakai **32 provinsi dengan batas tetap**, tanpa Papua, Papua Barat, dan 4 provinsi baru.
2. **Definisi umur berbeda antarsumber.** BPS: lansia 60+. SNLIK: 51–79 tahun. APJII 2026: Baby Boomers 61–79/62–80, Pre-Boomers 80+. Statistik Telekomunikasi: penduduk 5+. Tuliskan definisinya di catatan kaki setiap grafik.
3. **SNLIK berganti metode.** Hanya pasangan yang setara yang boleh dibandingkan (keberlanjutan 2024→2025; DNKI 2025→2026). Sampel 2026 (75.000) jauh lebih besar dari 2024–2025 (10.800). Siaran pers tidak memuat galat baku, jadi perbandingan ini deskriptif.
4. **Google Trends** adalah indeks relatif 0–100 per permintaan, bukan jumlah pencarian. "video AI" kemungkinan didominasi minat pada alat pembuat video AI secara umum, bukan khusus penipuan. Bacalah sebagai sinyal bahwa media sintetis makin arus utama.
5. **Korban kejahatan BPS** adalah kejahatan umum, bukan khusus penipuan digital, dan banyak RSE-nya >25%. Data ini tidak dipakai di indeks atau klaim.
6. **Tidak ada data usia korban × modus deepfake.** Analisis menunjukkan paparan, kerentanan, dan ancaman secara terpisah, tanpa klaim kausal.
7. **Angka sekunder** (IASC, GASA, IMDI): sebelum masuk poster, cocokkan ke rilis OJK, laporan GASA, atau siaran pers Komdigi. Di Oktober 2026 ada dua angka IASC yang berbeda (737.686 per 28 Okt vs 741.545 per 31 Okt) karena tanggal *cut-off* berbeda.
8. **Perkiraan jumlah lansia online (C35)** memakai populasi APJII 2026 (287,89 juta) × % lansia BPS 2025, jadi hanya perkiraan kasar.

## D. Ketentuan pakai
Publikasi BPS dan OJK adalah data publik pemerintah. Sitasi lembaga, judul, tahun, dan nomor tabel. Laporan APJII disitasi sebagai "APJII (2026)". Google Trends disitasi sebagai "Google Trends, diakses 18 Desember 2026".
