export type TypologyCode = 'T3' | 'T2' | 'T1' | 'Khusus';

export interface ProvincePoint {
  name: string;
  typology: TypologyCode;
  ikdl: number;
  internetPct: number;
  alonePct: number;
  lat: number;
  lon: number;
  rank?: number;
  isTop8?: boolean;
  note?: string;
}

export const TYPOLOGY_META: Record<
  TypologyCode,
  { label: string; count: number; color: string; hex: string; focus: string; description: string }
> = {
  T3: {
    label: 'T3 · Kerentanan Tinggi',
    count: 5,
    color: '#c85a3a',
    hex: 'bg-terracotta-500/15 text-terracotta-500 border-terracotta-500/30',
    focus: 'Pendampingan komunitas/keluarga & kader untuk Konfirmasi',
    description: 'Rata-rata lansia tinggal sendiri paling tinggi (7,8%). DIY, Kalsel, NTB, Jateng, Jatim.',
  },
  T2: {
    label: 'T2 · Paparan Tinggi',
    count: 11,
    color: '#d97706',
    hex: 'bg-amber-500/15 text-amber-400 border-amber-500/30',
    focus: 'Pengaman digital, filter penipuan & pengaturan HP aman',
    description: 'Rata-rata akses internet lansia tinggi (41,0%). Kepri, Kaltim, Sultra, Sumbar, Kalteng, dll.',
  },
  T1: {
    label: 'T1 · Sedang',
    count: 17,
    color: '#0d9488',
    hex: 'bg-teal-500/15 text-teal-400 border-teal-500/30',
    focus: 'Edukasi preventif keluarga & penguatan literasi keuangan',
    description: '17 provinsi dengan paparan dan kerentanan moderat (Jabar, Aceh, Sulsel, Bali, dll.).',
  },
  Khusus: {
    label: 'Khusus · Outlier Ekstrem',
    count: 5,
    color: '#6366f1',
    hex: 'bg-indigo-500/15 text-indigo-400 border-indigo-500/30',
    focus: 'Pendekatan spesifik: DKI & Papua (paparan sangat tinggi) vs 3 DOB Papua (akses rendah)',
    description: 'Papua tinggi karena rekening (63,63%), bukan internet (38,32%). Papua Selatan/Tengah/Pegunungan akses rendah.',
  },
};

export const TOP_8_PROVINCES: ProvincePoint[] = [
  { rank: 1, name: 'DI Yogyakarta', typology: 'T3', ikdl: 0.60, internetPct: 35.9, alonePct: 9.99, lat: -7.7956, lon: 110.3695, isTop8: true },
  { rank: 2, name: 'Kepulauan Riau', typology: 'T2', ikdl: 0.59, internetPct: 62.25, alonePct: 3.25, lat: 0.9167, lon: 104.45, isTop8: true },
  { rank: 3, name: 'Kalimantan Selatan', typology: 'T3', ikdl: 0.55, internetPct: 36.73, alonePct: 10.0, lat: -3.0926, lon: 115.2838, isTop8: true },
  { rank: 4, name: 'Kalimantan Timur', typology: 'T2', ikdl: 0.54, internetPct: 49.53, alonePct: 3.21, lat: 0.5387, lon: 116.4194, isTop8: true },
  { rank: 5, name: 'Sulawesi Tenggara', typology: 'T2', ikdl: 0.52, internetPct: 25.76, alonePct: 4.83, lat: -4.1449, lon: 122.1746, isTop8: true },
  { rank: 6, name: 'Sumatera Barat', typology: 'T2', ikdl: 0.51, internetPct: 39.64, alonePct: 4.94, lat: -0.7399, lon: 100.8, isTop8: true },
  { rank: 7, name: 'Nusa Tenggara Barat', typology: 'T3', ikdl: 0.51, internetPct: 23.92, alonePct: 7.01, lat: -8.6529, lon: 117.3616, isTop8: true },
  { rank: 8, name: 'Kalimantan Tengah', typology: 'T2', ikdl: 0.51, internetPct: 43.29, alonePct: 4.55, lat: -1.6815, lon: 113.3824, isTop8: true },
];

export const GLOBE_MARKERS_38: ProvincePoint[] = [
  ...TOP_8_PROVINCES,
  { name: 'Jawa Tengah', typology: 'T3', ikdl: 0.45, internetPct: 31.2, alonePct: 6.4, lat: -7.151, lon: 110.1403 },
  { name: 'Jawa Timur', typology: 'T3', ikdl: 0.46, internetPct: 29.8, alonePct: 6.1, lat: -7.5361, lon: 112.2384 },
  { name: 'Jawa Barat', typology: 'T1', ikdl: 0.49, internetPct: 36.91, alonePct: 5.7, lat: -6.9175, lon: 107.6191 },
  { name: 'Kalimantan Utara', typology: 'T2', ikdl: 0.49, internetPct: 43.14, alonePct: 2.82, lat: 3.0731, lon: 116.0414 },
  { name: 'DKI Jakarta', typology: 'Khusus', ikdl: 0.47, internetPct: 66.5, alonePct: 3.5, lat: -6.2088, lon: 106.8456, note: 'Paparan sangat tinggi' },
  { name: 'Papua', typology: 'Khusus', ikdl: 0.48, internetPct: 38.32, alonePct: 3.5, lat: -2.5337, lon: 140.7181, note: 'Rekening 63,63%' },
  { name: 'Papua Selatan', typology: 'Khusus', ikdl: 0.31, internetPct: 22.2, alonePct: 6.1, lat: -8.4932, lon: 140.4018, note: 'Akses sangat rendah' },
  { name: 'Papua Tengah', typology: 'Khusus', ikdl: 0.32, internetPct: 22.2, alonePct: 6.1, lat: -3.364, lon: 135.496, note: 'Akses sangat rendah' },
  { name: 'Papua Pegunungan', typology: 'Khusus', ikdl: 0.30, internetPct: 22.2, alonePct: 6.1, lat: -4.083, lon: 138.95, note: 'Akses sangat rendah' },
  { name: 'Sumatera Utara', typology: 'T2', ikdl: 0.44, internetPct: 40.5, alonePct: 3.7, lat: 2.1154, lon: 99.5451 },
  { name: 'Riau', typology: 'T2', ikdl: 0.44, internetPct: 42.1, alonePct: 3.4, lat: 0.2933, lon: 101.7068 },
  { name: 'Maluku', typology: 'T2', ikdl: 0.43, internetPct: 38.5, alonePct: 3.6, lat: -3.2385, lon: 130.1453 },
  { name: 'Papua Barat', typology: 'T2', ikdl: 0.43, internetPct: 39.2, alonePct: 3.5, lat: -1.3361, lon: 133.1747 },
  { name: 'Papua Barat Daya', typology: 'T2', ikdl: 0.42, internetPct: 40.0, alonePct: 3.6, lat: -0.876, lon: 131.255 },
  { name: 'Aceh', typology: 'T1', ikdl: 0.41, internetPct: 30.1, alonePct: 3.4, lat: 4.6951, lon: 96.7494 },
  { name: 'Bali', typology: 'T1', ikdl: 0.42, internetPct: 34.0, alonePct: 3.5, lat: -8.3405, lon: 115.092 },
  { name: 'Sulawesi Selatan', typology: 'T1', ikdl: 0.41, internetPct: 30.3, alonePct: 3.4, lat: -3.6688, lon: 119.974 },
];

export const INTERNET_TREND_SERIES = [
  { tahun: '2021', lansia: 14.1, penduduk: null },
  { tahun: '2022', lansia: 19.42, penduduk: 66.48 },
  { tahun: '2023', lansia: 22.87, penduduk: 69.21 },
  { tahun: '2024', lansia: 26.42, penduduk: 72.78 },
  { tahun: '2025', lansia: 34.13, penduduk: 77.63 },
];

export const FORECAST_SERIES = [
  { tahun: '2021', lansiaAktual: 14.1, lansiaMedian: null, nasional: null, s1: 0.79, s2: 0.79, s3: 0.79 },
  { tahun: '2025', lansiaAktual: 34.13, lansiaMedian: 34.13, nasional: 77.63, s1: 0.79, s2: 0.79, s3: 0.79 },
  { tahun: '2028', lansiaAktual: null, lansiaMedian: 50.2, nasional: 84.5, s1: 1.42, s2: 1.05, s3: 0.81 },
  { tahun: '2030', lansiaAktual: null, lansiaMedian: 60.7, nasional: 87.8, s1: 1.77, s2: 1.11, s3: 0.67 },
  { tahun: '2035', lansiaAktual: null, lansiaMedian: 78.4, nasional: 91.8, s1: 2.49, s2: 0.69, s3: 0.37 },
  { tahun: '2040', lansiaAktual: null, lansiaMedian: 87.5, nasional: 93.7, s1: 2.75, s2: 0.54, s3: 0.38 },
  { tahun: '2045', lansiaAktual: null, lansiaMedian: 92.3, nasional: 94.8, s1: 2.88, s2: 0.48, s3: 0.39 },
];

export const FOUR_DOORS = [
  { title: 'Telepon Biasa', desc: 'Kloning suara anak atau cucu yang panik menelepon langsung ke nomor seluler.' },
  { title: 'Tautan (Link)', desc: 'Pesan WhatsApp berisi tautan palsu mengatasnamakan bank, kurir, atau bansos.' },
  { title: 'Video Deepfake', desc: 'Wajah dan suara tokoh publik direkayasa menawarkan investasi atau obat.' },
  { title: 'Gambar & Iklan', desc: 'Poster promo palsu di media sosial yang mengarahkan ke transfer atau pencurian kode.' },
];

export const KASIH_STEPS = [
  {
    letter: 'K',
    title: 'Konfirmasi',
    phase: 'Saat Curiga',
    detail: 'Tanya dan pastikan kabarnya ke anggota keluarga lain atau orang tepercaya di sekitar.',
  },
  {
    letter: 'A',
    title: 'Atur HP Aman',
    phase: 'Sebelum Kejadian',
    detail: 'Matikan unduh otomatis WhatsApp, nyalakan pemblokir spam, dan pasang batas transfer harian.',
  },
  {
    letter: 'S',
    title: 'Stop',
    phase: 'Saat Curiga',
    detail: 'Tahan kalau diminta uang, kode OTP, atau klik tautan lewat pintu mana pun. Jangan langsung dituruti.',
  },
  {
    letter: 'I',
    title: 'Ingat Sandi',
    phase: 'Sebelum Kejadian',
    detail: 'Sepakati satu kata sandi keluarga yang hanya keluarga tahu. Jangan ditulis di kartu.',
  },
  {
    letter: 'H',
    title: 'Hubungi Balik',
    phase: 'Saat Curiga',
    detail: 'Pakai nomor atau situs resmi yang dicari sendiri dari kontak, bukan dari pesan atau panggilan yang masuk.',
  },
];

export const STAKEHOLDERS = [
  {
    actor: 'Keluarga',
    action: 'Jalankan kebiasaan KASIH: sebelum, saat curiga, dan kalau telanjur.',
    evidence: 'Selisih HP dan internet 18,1 poin [C11]',
    metric: 'Kartu KASIH: dapat → terisi → paham → dipakai',
  },
  {
    actor: 'Posyandu Lansia & PKK',
    action: 'Simulasi berkala 10–15 menit, mulai dari 8 provinsi prioritas & lansia tinggal sendiri.',
    evidence: 'Indeks dan tipologi provinsi [C20–C22, K05]',
    metric: 'Cakupan Posyandu Lansia di provinsi prioritas',
  },
  {
    actor: 'OJK & Bank',
    action: 'Edukasi saat membuka rekening, kontak tepercaya (Trusted Contact), jeda transfer pertama.',
    evidence: 'Selisih inklusi dan literasi 30,5 poin [C15]',
    metric: 'Selisih usia 51–79 turun di SNLIK berikutnya',
  },
  {
    actor: 'Platform & Komdigi',
    action: 'Percepat label konten AI, verifikasi pengiklan finansial, mode "HP Aman Lansia".',
    evidence: 'Lonjakan minat AI [C26]; fitur anti-penipuan APJII [C32]',
    metric: 'Porsi iklan finansial terverifikasi & pemakaian fitur 60+',
  },
  {
    actor: 'IASC & Polri',
    action: 'Kanal lapor telepon dengan operator manusia & blokir lintas bank lebih cepat.',
    evidence: 'Dana kembali baru 22,2% [C29]',
    metric: 'Tingkat lapor dan rasio pemulihan dana',
  },
];

export const SWOT_ITEMS = [
  {
    code: 'S',
    label: 'Strength (Kekuatan)',
    tone: 'border-emerald-500/30 bg-emerald-500/5',
    text: 'Data utama dari BPS dan OJK mencakup 38 provinsi; solusi berlapis (KASIH + 4 aktor) dan tidak bergantung pada aplikasi.',
  },
  {
    code: 'W',
    label: 'Weakness (Kelemahan)',
    tone: 'border-amber-500/30 bg-amber-500/5',
    text: 'Belum ada data usia korban deepfake; proyeksi hanya bertumpu pada 5 titik tahunan; efektivitas solusi belum diuji lapangan.',
  },
  {
    code: 'O',
    label: 'Opportunity (Peluang)',
    tone: 'border-sky-500/30 bg-sky-500/5',
    text: 'Bisa dijalankan lewat Posyandu Lansia dan PKK; sejalan dengan peran OJK/Komdigi serta SDG 4, 10, dan 16.',
  },
  {
    code: 'T',
    label: 'Threat (Ancaman)',
    tone: 'border-terracotta-500/30 bg-terracotta-500/10',
    text: 'Minat pencarian video AI melonjak (indeks 26 → 66 pada Jul–Agu 2024); di usia 51–79 tahun, 90,51% memakai produk keuangan tapi baru 60,01% yang paham.',
  },
];

export const JURY_QA = [
  {
    q: 'Kenapa tidak LightGBM atau Random Forest?',
    a: 'Model pohon tidak bisa memproyeksikan ke luar rentang data latih, dan datanya terlalu sedikit (5–8 titik tahunan).',
  },
  {
    q: 'Kenapa tidak ARIMA?',
    a: 'Hanya tersedia 4–8 titik tahunan, terlalu pendek untuk identifikasi parameter ARIMA yang stabil.',
  },
  {
    q: 'Kenapa pembandingnya penduduk 5+?',
    a: 'Itu deret waktu konsisten yang tersedia di Statistik Telekomunikasi BPS untuk perbandingan multi-tahun.',
  },
  {
    q: 'Apakah lansia korban terbanyak deepfake?',
    a: 'Datanya belum ada secara terbuka, jadi kami jujur tidak mengklaimnya—kami menunjukkan paparan, kerentanan, dan ancaman secara terpisah.',
  },
  {
    q: 'Kenapa pencarian "penipuan online" turun di Google Trends?',
    a: 'Google Trends mengukur minat pencarian relatif, bukan jumlah kejadian aktual. Laporan ke IASC tetap lebih dari 1.000 per hari.',
  },
  {
    q: 'Seberapa baik hasil klastering provinsinya?',
    a: 'Silhouette 0,525 (K-Means k=3, bootstrap ARI 0,96) termasuk wajar dan stabil setelah lima provinsi ekstrem dipisahkan lewat LOF.',
  },
];

export const FIGURE_GALLERY = [
  { file: 'fig01_tren_internet_lansia_vs_penduduk.png', title: 'Fig 01 · Tren Internet Lansia 60+ vs Penduduk 5+ (2021–2025)' },
  { file: 'fig03_disparitas_lansia_2025.png', title: 'Fig 03 · Disparitas Paparan Lansia 2025 (HP, Rekening, Internet)' },
  { file: 'fig04_snlik_literasi_inklusi.png', title: 'Fig 04 · Inklusi vs Literasi Keuangan SNLIK 2026' },
  { file: 'fig17_peta_kebutuhan_lansia.png', title: 'Fig 17 · Peta Kebutuhan Perlindungan Lansia per Provinsi' },
  { file: 'fig07_google_trends.png', title: 'Fig 07 · Tren Pencarian Video AI, Suara AI & Deepfake' },
  { file: 'fig11_forecast_internet_2045.png', title: 'Fig 11 · Proyeksi Akses Internet Hingga 2045 (Kurva-S)' },
  { file: 'fig15_risiko_penipuan_lansia_2045.png', title: 'Fig 15 · Tiga Skenario Risiko Korban Kejahatan Hingga 2045' },
  { file: 'fig16_uji_model_lansia.png', title: 'Fig 16 · Uji Asumsi & Evaluasi Model Proyeksi Lansia' },
];
