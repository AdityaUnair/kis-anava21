# Perbandingan Contoh Analisis + Data Relevan: KIS ANAVA #21

> Disusun 18 Des 2026. Topik tim: penipuan video/suara palsu AI terhadap lansia (subtema Digital Transformation).
>
> **Catatan sumber:** Google Doc tim tidak memuat contoh analisis yang sudah jadi. Isinya rencana 5 grafik (Zona 2) dan aturan metodologi. Contoh analisis yang ada di Google Drive kamu dan dipakai sebagai pembanding:
> - **Contoh A:** `INFOGRAFIS_KELOMPOK 6_SD-A2.pdf`, analisis antrean kasir Tianlala dengan model M/G/1
> - **Contoh B:** `INFOGRAFIS_KELOMPOK 3_SD-A2.pdf`, survei sentimen mahasiswa dalam 3 fase. Teks PDF ini hanya terbaca sebagian karena sebagian besar isinya berupa gambar.

---

## 1. Perbandingan tiga pendekatan analisis

| Aspek | Contoh A: Antrean M/G/1 | Contoh B: Sentimen 3 fase | Rencana tim: Deepfake & lansia |
|---|---|---|---|
| Jenis data | Primer (observasi langsung, n = 53 + 62) | Primer (survei panel, n = 97) | Sekunder (BPS, OJK, Komdigi, APJII, GASA, Mafindo) |
| Jenis analisis | **Inferensial/model**: λ, μ, ρ, validasi model vs pengamatan, analisis biaya, skenario what-if | Perubahan/transisi antarfase (tetap vs pindah) | Deskriptif: tren, perbandingan, callout angka |
| Struktur cerita | Pertanyaan bernomor 1–9 ("Kenapa diteliti?", "Perlu tambah kasir?") | Kronologi fase 1, 2, 3 | 4 zona emosional, dari pembuka sampai solusi |
| Skala | Lokal (1 toko) | Lokal (1 kelas/angkatan) | **Nasional** (cocok untuk tema "Indonesia in Data") |
| Rekomendasi | Ada, berbasis angka (biaya kasir ke-2) | Tidak terlihat | Ada, sangat lengkap (5 aktor) |
| Keterbatasan ditulis? | **Ya** ("masih berupa indikasi", selisih model ±21 detik) | Belum terlihat | Ada di aturan internal, belum direncanakan tampil di poster |

### Contoh A (M/G/1)
**Kelebihan**
- Metodenya jelas dan bisa dipertanggungjawabkan. Ada alasan pemilihan M/G/1 dibanding M/M/1, ada validasi terhadap data nyata, dan ada selang kepercayaan 95%. Ini persis yang dicari kriteria "Analisis data: ketepatan pemilihan metode".
- Ada analisis sensitivitas ("Kedatangan naik 50%", ambang biaya tunggu Rp37.584/jam), jadi rekomendasinya tidak asal.
- Struktur pertanyaan bernomor memudahkan pembaca mengikuti alur, cocok untuk kriteria "sistematika" (25%).
- Keterbatasan ditulis jujur, sehingga juri sulit menyerang.

**Kekurangan**
- Terlalu teknis untuk publik (λ, μ, ρ). KIS menilai "mudah dipahami".
- Sangat padat angka, dan visual kalah dominan dari teks.
- Lingkupnya lokal, jadi tidak bisa ditiru mentah-mentah untuk tema nasional.

### Contoh B (Sentimen 3 fase)
**Kelebihan**
- Data primer milik sendiri, sehingga orisinalitasnya tinggi.
- Pesan intinya cepat ditangkap: "60 dari 97 orang ganti sentimen".
- Analisis transisi (37 tetap, 43 pindah sekali, dan seterusnya) cocok divisualkan sebagai Sankey/alluvial.

**Kekurangan**
- Bahasanya kasual ("Jadi iya, banyak yang berubah"), padahal KIS mewajibkan EYD di deskripsi dan poster perlu bahasa formal.
- Isu politik dan istilah sensitif berisiko untuk aturan SARA/norma.
- Sampel kecil dan non-acak, dan generalisasinya tidak dibatasi secara eksplisit.

### Rencana tim
**Kelebihan**
- Sumber resmi berlapis dan berskala nasional, sesuai tema "Indonesia in Data".
- Aturan anti-ecological-fallacy dan pemisahan survei vs data registrasi sudah lebih matang daripada kedua contoh.
- Angle *no victim blaming* dan solusi 5 aktor kuat untuk kriteria Kebermanfaatan (25%).

**Kekurangan**
- **Belum ada analisis yang "dikerjakan" tim.** Semua angka masih berupa kutipan. Juri statistika bisa bertanya, "metodenya apa?"
- **Mata rantai lansia dan deepfake tidak ada di data mana pun.** Tidak ada tabulasi silang usia korban × modus AI. Tim sudah sadar akan hal ini, tapi poster butuh cara jujur untuk menjembatani kedua sisi (lihat bagian 3, analisis A5).
- 5 grafik + banyak callout berisiko padat, masalah yang sama dengan Contoh A.
- Ada angka di Google Doc yang tidak cocok atau tidak ditemukan sumbernya (lihat bagian 2).

### Yang sebaiknya dipinjam dari contoh
1. **Dari A:** judul seksi berupa pertanyaan ("Seberapa cepat lansia masuk dunia digital?", "Apakah perlindungannya ikut naik?"), satu skenario *what-if*, dan kotak "Keterbatasan" kecil di footer.
2. **Dari B:** jika sempat, lakukan mini-uji persepsi primer (uji buta video asli vs AI), visualkan dengan sederhana, dan sertakan n serta disclaimer.
3. **Hindari dari keduanya:** notasi teknis tanpa terjemahan, dan bahasa kasual.

---

## 2. Cek angka di Google Doc terhadap sumber yang saya temukan

| Angka di Google Doc | Hasil pencarian | Status |
|---|---|---|
| Lansia akses internet 14,10% (2021) → 34,13% (2025) | Cocok. Seri lengkapnya: **14,10 · 19,42 · 22,87 · 26,42 · 34,13** (BPS via GoodStats). Ditemukan juga: **52,23% lansia memakai HP (2025)** | ✅ (verifikasi ke PDF BPS) |
| IMDI 2025 = 44,53; Infrastruktur 53,06 | Cocok (Bisnis, siaran pers Komdigi) | ✅ |
| IMDI pilar Pemberdayaan **34,32** | Bisnis.com menulis **34,42** | ⚠️ Beda, cek portal IMDI |
| IMDI Literasi Digital 58,25 → 49,28 | Ada liputan GoodStats bahwa literasi turun, tapi angka pastinya tidak terkonfirmasi | ⚠️ Cek metodologi |
| SNLIK 2026, kelompok 51–79 terendah | **Ada angka pastinya:** literasi 60,01% (nasional 69,57%), inklusi 90,51% | ✅ + angka baru |
| APJII 2026: Boomer 60,62%, Pre-Boomer 22,10% | Cocok (GoodStats). Pembanding 2025: 59,40% dan 20,88% | ✅ (satu sumber) |
| IASC: 780.706 laporan, 792.397 rekening diblokir | Cocok (Kontan, Bisnis). **Tambahan:** dana diblokir Rp950,98 miliar, dikembalikan Rp210,89 miliar | ✅ + angka baru |
| GASA 2026: 70% terpapar, 73% via WA, n = 1.160 | Cocok. **Tambahan:** 83% via platform pesan langsung, rata-rata kerugian Rp4,89 juta per korban, survei Mar–Apr 2026 | ✅ |
| Mafindo: 343 dari 2.115 artikel (16,2%) konten AI | **Tidak ditemukan.** Yang ditemukan: artikel cek fakta Turnbackhoax yang memakai detektor AI berjumlah 81 (2024), 145 (2025), dan 112 (2026, s.d. Agustus) | ❌ Wajib cek dashboard Mafindo, atau ganti dengan angka ini |
| (belum ada di Doc) | **IASC: 1.379 laporan penipuan terindikasi AI** (22 Nov 2024–Juni 2026). Modus terbanyak: **investasi dengan deepfake tokoh publik**, disusul fake call kloning suara/wajah | 🆕 Sangat relevan |
| (belum ada di Doc) | Komdigi mengutip Sensity AI: konten deepfake naik 550% sejak 2019 | 🆕 Lemah: data pihak ketiga, rentang multi-tahun. Footnote saja |

---

## 3. Usulan analisis yang bisa "dikerjakan" tim (dengan angka nyata)

### A1. Tren dan percepatan akses internet lansia (line chart + anotasi)
| Tahun | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| % lansia akses internet | 14,10 | 19,42 | 22,87 | 26,42 | 34,13 |
| Kenaikan (poin persen) | – | +5,32 | +3,45 | +3,55 | **+7,71** |

- Hasil: **2,42 kali lipat dalam 4 tahun, CAGR ±24,7% per tahun.** Lonjakan terbesar terjadi pada 2024–2025.
- Metode: selisih poin persen + *compound annual growth rate*.
- Pesan: lansia **tidak tertinggal**, mereka masuk dengan cepat. Ini mendukung judul "Mereka Tidak Tertinggal".
- Pengembangan: bandingkan dengan persentase nasional (BPS tabel 840, penduduk 5+ yang mengakses internet) untuk melihat laju lansia vs nasional.

### A2. Kesenjangan "terakses tapi belum paham" (dumbbell chart, SNLIK 2026), **analisis terkuat**
| Kelompok umur | Literasi | Inklusi | **Gap (inklusi − literasi)** |
|---|---|---|---|
| 15–17 | 56,04 | 89,13 | 33,09 |
| 18–25 | 73,32 | 95,69 | 22,37 |
| 26–35 | 78,70 | 96,27 | **17,57** (terkecil) |
| 36–50 | 73,81 | 94,76 | 20,95 |
| **51–79** | **60,01** | **90,51** | **30,50** |

- Hasil: 9 dari 10 warga usia 51–79 sudah memakai produk keuangan, tapi hanya 6 dari 10 yang paham. Gapnya **30,5 poin, hampir dua kali gap usia 26–35.**
- Literasi usia 51–79 hanya 0,86 kali rata-rata nasional (selisih 9,56 poin).
- Pesan: akses lebih cepat daripada pemahaman. Di celah inilah penipu masuk. Kesimpulan ini sahih secara data dan tidak menyalahkan korban.
- Catatan kaki: SNLIK memakai rentang 51–79, bukan 60+ seperti BPS.

### A3. Infrastruktur jalan duluan, pemberdayaan tertinggal (bar chart, IMDI 2025)
- Infrastruktur & Ekosistem 53,06 vs Pemberdayaan 34,42, **selisih 18,64 poin**.
- Pesan: negara membangun "jalan tol digital" lebih cepat daripada "SIM"-nya. Ini mendukung sisi "Kita yang Terlambat".
- Tren skor total: 37,80 (2022), 43,18 (2023), 43,34 (2024), 44,53 (2025). Kenaikannya melambat.

### A4. Penetrasi menurut generasi (APJII 2026)
- Nasional 81,72%, Boomer 60,62%, Pre-Boomer 22,10%. Gap nasional vs Boomer 21,1 poin.
- Pakai sebagai pelengkap A1 saja, karena definisi usianya berbeda.

### A5. Corong "puncak gunung es" (funnel), jembatan jujur antara lansia dan deepfake
```
GASA 2026 (survei, n = 1.160):  70% pernah terpapar upaya penipuan
                                10% mengalami kerugian finansial
                                 3% melapor ke otoritas
IASC (data registrasi):     780.706 laporan penipuan (s.d. 30 Nov 2026)
                              1.379 laporan terindikasi AI (s.d. Jun 2026)
```
- Pesan: kasus AI yang **tercatat** sangat sedikit, bukan karena jarang, tetapi karena **hanya 3% korban yang melapor** dan deepfake sulit dikenali. Angka resmi adalah batas bawah.
- **Wajib** diberi label berbeda: survei (estimasi) vs registrasi (aktual), sesuai aturan tim sendiri.
- Jangan dibuat menjadi satu corong matematis karena basisnya berbeda. Gambarkan sebagai dua blok bertingkat.

### A6. Efektivitas penanganan (callout)
- Dana korban diblokir Rp950,98 miliar dan baru **22,2%** (Rp210,89 miliar) yang dikembalikan.
- Pesan: pencegahan di hulu (keluarga, platform) lebih penting karena pemulihan di hilir terbatas. Ini mendukung Zona 4.

### A7. (Opsional, pinjam dari Contoh B) Mini-uji persepsi primer
- Tampilkan 6–10 klip pendek (campuran asli dan AI) ke sekitar 30 lansia dan 30 anak muda, lalu catat akurasi tebakan.
- Tampilkan sebagai grafik sederhana + **n, teknik sampling, dan disclaimer "ilustrasi lokal, bukan representasi nasional"**.
- Nilai plus besar untuk orisinalitas, tapi hanya kalau waktu memungkinkan.

### Saran isi final Zona 2 (4 grafik, bukan 5)
1. **A1**: line chart tren lansia online. "Mereka tidak tertinggal."
2. **A2**: dumbbell literasi vs inklusi. "Akses lebih cepat daripada pemahaman."
3. **A3**: bar IMDI. "Infrastruktur lebih cepat daripada pemberdayaan."
4. **A5**: blok bertingkat GASA/IASC. "Yang tercatat hanya puncak gunung es."

Lalu A6 menjadi callout di Zona 4, dan donut Mafindo dihapus atau diganti 1 angka saja setelah diverifikasi.

---

## 4. Kasus faktual untuk Zona 3 (perlu dicek ke kanal cek fakta)
- Video AI palsu Presiden Prabowo dan APK penipuan atas nama PT Taspen yang menguras rekening lansia, dicatat di Buklet Cyber Security 2026 BPSDM Komdigi.
- Deepfake Menteri Keuangan, disorot Mafindo (ANTARA).
- OJK: modus AI terbanyak adalah investasi dengan deepfake tokoh publik. Ini sesuai dengan Modus A tim.
→ Pilih 2 kasus, lalu ambil artikel verifikasinya dari turnbackhoax.id atau cekfakta.com sebagai sumber.

---

## Sumber
- BPS, Statistik Penduduk Lanjut Usia 2025: https://www.bps.go.id/id/publication/2025/12/12/868d335b088dcddc3ddee052/statistik-penduduk-lanjut-usia-2025.html
- GoodStats, Akses internet lansia 2021–2025: https://data.goodstats.id/statistic/akses-internet-lansia-terus-meningkat-capai-34-pada-2025-FxJIB
- BPS, Siaran SNLIK 2026: https://www.bps.go.id/id/news/2026/08/22/936/indeks-literasi-dan-inklusi-keuangan-masyarakat-meningkat--ojk--lps--dan-bps-umumkan--hasil-survei-nasional-literasi-dan-inklusi-keuangan--snlik--tahun-2026.html
- OJK, SPB 152 SNLIK 2026 (PDF): https://www.ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Documents/Pages/Hasil-SNLIK-Tahun-2026/SPB%20152%20Indeks%20Literasi%20dan%20Inklusi%20Keuangan%20Masyarakat%20Meningkat%2c%20OJK%2c%20LPS%2c%20dan%20BPS%20Umumkan%20Hasil%20Survei%20Nasional%20Literasi%20dan%20Inklusi%20Keuangan%20%28SNLIK%29%20Tahun%202026.pdf
- Bisnis, IMDI 2025 per pilar: https://teknologi.bisnis.com/read/20251006/101/1917721/skor-digital-ri-imdi-capai-4453-infrastruktur-tertinggi-pemberdayaan-terendah
- Komdigi, Siaran pers IMDI 2025: https://infopublik.id/kategori/siaran-pers/940595/siaran-pers-imdi-2025-naik-ke-4453-indonesia-makin-cakap-digital
- GoodStats, APJII 2026 per generasi: https://data.goodstats.id/statistic/bukan-gen-z-tingkat-penetrasi-internet-milenial-tertinggi-di-indonesia-2026-waKAy
- Bisnis, IASC 792.397 rekening & dana Rp950,98 M: https://finansial.bisnis.com/read/20261208/55/2027979/ojk-blokir-792397-rekening-terindikasi-scam-amankan-rp95098-miliar-dana-korban
- Kontan, IASC 780.706 laporan: https://keuangan.kontan.co.id/news/iasc-terima-780706-laporan-kasus-penipuan-hingga-november-2026
- Kontan, IASC 1.379 laporan berbasis AI: https://keuangan.kontan.co.id/news/per-juni-2026-iasc-terima-1379-laporan-penipuan-terindikasi-memanfaatkan-ai
- Katadata, 6 modus penipuan AI (OJK): https://katadata.co.id/finansial/keuangan/6a71e479d5349/ojk-ungkap-6-modus-penipuan-keuangan-berbasis-ai-sudah-ada-1379-kasus
- Bisnis, GASA 2026 Rp104 T: https://teknologi.bisnis.com/read/20261122/84/2023413/gasa-proyeksi-kerugian-akibat-scam-di-ri-tembus-rp104-triliun-2026-meningkat-112
- Katadata, GASA 2026 (73% WA, rata-rata Rp4,9 juta): https://katadata.co.id/digital/teknologi/6afc1ffaeca3b/kerugian-warga-ri-imbas-penipuan-rp-104-triliun-rerata-korban-rugi-rp-4-9-juta
- BPSDM Komdigi, Buklet Cyber Security 2026: https://bpsdm.komdigi.go.id/upt/yogyakarta/downloads/5/20260909113731-Buklet-Cyber-Security-2026.pdf
- Bloomberg Technoz, Komdigi deepfake 550%: https://www.bloombergtechnoz.com/detail-news/83648/komdigi-sebut-konten-deepfake-naik-550
- ANTARA, Mafindo soal deepfake Menkeu: https://megapolitan.antaranews.com/berita/428341/mafindo-sebut-video-deepfake-menkeu-bukti-konten-palsu-mudah-adu-domba
