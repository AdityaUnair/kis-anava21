"""Kompilasi angka yang hanya tersedia sebagai teks/grafik di laporan atau siaran pers.

Setiap baris membawa: sumber, halaman/tautan, dan status verifikasi:
- "primer-unduhan" : dibaca langsung dari PDF yang diunduh ke data/raw (dicek manual/visual)
- "sekunder-media" : dikutip dari pemberitaan media atas rilis resmi; PDF/rilis aslinya tidak diunduh

Output: data/processed/compiled_*.csv
"""
import csv, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "processed")
TXT = os.path.join(ROOT, "data", "interim", "text")


def write(name, header, rows):
    p = os.path.join(OUT, name)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print(name, len(rows))


# 1) SNLIK per kelompok umur -------------------------------------------------------------
S24 = "data/raw/ojk/snlik_2024_sp.pdf hlm 5"
S25 = "data/raw/ojk/snlik_2025_sp69.pdf hlm 7"
S26 = "data/raw/ojk/snlik_2026_spb152.pdf hlm 2-3"
snlik = []
for tahun, metode, src, n, lit, inc in [
    (2024, "keberlanjutan", S24, 10800, [51.70, 70.19, 74.82, 71.72, 52.51], [57.96, 79.21, 84.28, 81.51, 63.53]),
    (2025, "keberlanjutan", S25, 10800, [51.68, 73.22, 74.04, 72.05, 54.55], [74.00, 89.96, 86.10, 85.81, 66.88]),
    (2025, "cakupan_dnki", S25, 10800, [51.86, 73.26, 74.05, 72.12, 55.03], [91.32, 95.07, 93.52, 94.11, 89.70]),
    (2026, "komprehensif(dnki)", S26, 75000, [56.04, 73.32, 78.70, 73.81, 60.01], [89.13, 95.69, 96.27, 94.76, 90.51]),
]:
    for g, l, i in zip(["15-17", "18-25", "26-35", "36-50", "51-79"], lit, inc):
        snlik.append([tahun, metode, g, l, i, n, src, "primer-unduhan"])
# angka nasional
for tahun, metode, l, i, src in [(2024, "keberlanjutan", 65.43, 75.02, S24), (2025, "keberlanjutan", 66.46, 80.51, S25),
                                 (2025, "cakupan_dnki", 66.64, 92.74, S25), (2026, "komprehensif(dnki)", 69.57, 93.61, S26)]:
    snlik.append([tahun, metode, "nasional", l, i, None, src, "primer-unduhan"])
write("compiled_snlik_umur.csv", ["tahun", "metode", "kelompok_umur", "literasi_pct", "inklusi_pct", "n_sampel",
                                  "sumber", "status"], snlik)

# 2) APJII 2026 ------------------------------------------------------------------------
A = "data/raw/apjii/apjii_survei_penetrasi_2026.pdf"
gen = ["Gen Z", "Millennial", "Gen X", "Baby Boomers", "Pre Boomers"]
rows = []
for g, pen, kon, samp, anti in zip(gen, [89.02, 90.34, 80.70, 60.62, 22.10], [39.83, 28.87, 21.10, 8.65, 1.55],
                                   [38.51, 27.46, 21.23, 10.59, 2.21], [23.2, 23.6, 24.7, 26.1, 28.9]):
    rows += [[g, "penetrasi_internet_pct", pen, f"{A} hlm 24"], [g, "kontribusi_pengguna_pct", kon, f"{A} hlm 24"],
             [g, "porsi_sampel_pct", samp, f"{A} hlm 10"], [g, "fitur_anti_penipuan_terpenting_pct", anti, f"{A} hlm 44"]]
for item, v26, v25 in [("penipuan_online", 13.6, 22.1), ("pencurian_data_hack_phising", 7.8, 14.3),
                       ("perangkat_terkena_virus", 7.4, 10.9), ("tidak_dapat_akses_akun", 4.2, 6.5),
                       ("kasus_lain", 3.6, 4.6), ("tidak_tahu_tidak_pernah", 63.3, 41.4)]:
    rows += [["semua", f"kasus_keamanan_{item}_2026_pct", v26, f"{A} hlm 37"],
             ["semua", f"kasus_keamanan_{item}_2025_pct", v25, f"{A} hlm 37"]]
rows += [["semua", "n_responden", 8700, f"{A} metodologi"], ["semua", "penetrasi_nasional_pct", 81.72, f"{A} ringkasan"],
         ["semua", "populasi_juta", 287.89, f"{A} ringkasan"]]
write("compiled_apjii_2026.csv", ["generasi", "indikator", "nilai", "sumber", "status"], [r + ["primer-unduhan"] for r in rows])

# 3) BPS lansia 2025 menurut karakteristik (Tabel 3.4, 6.3, 6.8) ---------------------------------
lines = open(os.path.join(TXT, "lansia_2025.txt"), encoding="utf-8").read().splitlines()


def block(title, n=40):
    i = max(k for k, l in enumerate(lines) if l.startswith(title))
    return lines[i:i + n]


def grab(blk, labels, ncol):
    out = {}
    for l in blk:
        s = l.strip()
        for lab in labels:
            if s.startswith(lab):
                nums = re.findall(r"\d{1,3},\d{2}", s[len(lab):])
                if len(nums) >= ncol and lab not in out:
                    out[lab] = [float(x.replace(",", ".")) for x in nums[:ncol]]
    return out


LAB = ["Total", "Laki-Laki", "Perempuan", "Lansia Muda (60–69 tahun)", "Lansia Madya (70–79 tahun)",
       "Lansia Tua (80+ tahun)", "Nondisabilitas", "Disabilitas", "20% Teratas", "40% Menengah", "40% Terbawah",
       "Perkotaan", "Perdesaan"]
rows = []
t34 = grab(block("Tabel 3.4  Persentase Lansia yang Memiliki Akses Teknologi", 60), LAB, 3)
for k, v in t34.items():
    rows += [[k, "hp_pakai_pct", v[0], "Tabel 3.4"], [k, "komputer_pct", v[1], "Tabel 3.4"], [k, "internet_pct", v[2], "Tabel 3.4"]]
t63 = grab(block("Tabel 6.3  Persentase Lansia yang Memiliki Rekening Tabungan"), LAB, 3)
for k, v in t63.items():
    rows += [[k, "rekening_pct", v[2], "Tabel 6.3"]]
t68 = grab(block("Tabel 6.8  Persentase Lansia yang Pernah Menjadi Korban Kejahatan"), LAB, 3)
for k, v in t68.items():
    rows += [[k, "korban_kejahatan_pct", v[2], "Tabel 6.8"]]
write("compiled_bps_lansia_karakteristik_2025.csv", ["karakteristik", "indikator", "nilai", "tabel", "sumber", "status"],
      [r + ["data/raw/bps/statistik_penduduk_lansia_2025.pdf", "primer-unduhan"] for r in rows])

# 4) IASC / GASA / Mafindo (sekunder-media) ---------------------------------------------------
M = "sekunder-media"
rows = [
    ["IASC", "2026-01-14", "laporan_kumulatif", 432637, "laporan", "https://tirto.id/mafindo-kerugian-masyarakat-akibat-scam-capai-rp91-triliun-hrwa", M],
    ["IASC", "2026-01-14", "kerugian_dilaporkan_kumulatif", 9.1, "Rp triliun", "https://tirto.id/mafindo-kerugian-masyarakat-akibat-scam-capai-rp91-triliun-hrwa", M],
    ["IASC", "2026-06-30", "laporan_terindikasi_ai_kumulatif", 1379, "laporan", "https://keuangan.kontan.co.id/news/per-juni-2026-iasc-terima-1379-laporan-penipuan-terindikasi-memanfaatkan-ai", M],
    ["IASC", "2026-10-28", "laporan_kumulatif", 737686, "laporan", "https://www.mediakompeten.co.id/ojk-laporan-penipuan-iasc", M],
    ["IASC", "2026-10-28", "rekening_diblokir_kumulatif", 743589, "rekening", "https://finansial.bisnis.com/read/20261105/563/2018868/ojk-blokir-743589-rekening-terkait-scam-selamatkan-dana-korban-rp9675-miliar", M],
    ["IASC", "2026-10-31", "laporan_kumulatif", 741545, "laporan", "https://www.koranmanado.co.id/iasc-laporan-penipuan-blokir-rekening", M],
    ["IASC", "2026-10-31", "rekening_diblokir_kumulatif", 748284, "rekening", "https://www.koranmanado.co.id/iasc-laporan-penipuan-blokir-rekening", M],
    ["IASC", "2026-11-30", "laporan_kumulatif", 780706, "laporan", "https://keuangan.kontan.co.id/news/iasc-terima-780706-laporan-kasus-penipuan-hingga-november-2026", M],
    ["IASC", "2026-11-30", "rekening_diblokir_kumulatif", 792397, "rekening", "https://finansial.bisnis.com/read/20261208/55/2027979/ojk-blokir-792397-rekening-terindikasi-scam-amankan-rp95098-miliar-dana-korban", M],
    ["IASC", "2026-11-30", "rekening_terverifikasi_kumulatif", 1583947, "rekening", "https://www.mediakompeten.co.id/iasc-catat-laporan-penipuan-november", M],
    ["IASC", "2026-11-30", "dana_diblokir_kumulatif", 950.98, "Rp miliar", "https://finansial.bisnis.com/read/20261208/55/2027979/ojk-blokir-792397-rekening-terindikasi-scam-amankan-rp95098-miliar-dana-korban", M],
    ["IASC", "2026-11-30", "dana_dikembalikan_kumulatif", 210.89, "Rp miliar", "https://maklumat.id/hampir-800-ribu-rekening-diblokir-dana-korban-penipuan-tembus-rp950-miliar/", M],
    ["GASA", "2026-04-30", "terpapar_upaya_penipuan_pct", 70, "% responden", "https://teknologi.bisnis.com/read/20261122/84/2023413/gasa-proyeksi-kerugian-akibat-scam-di-ri-tembus-rp104-triliun-2026-meningkat-112", M],
    ["GASA", "2025-04-30", "terpapar_upaya_penipuan_pct", 66, "% responden", "https://teknologi.bisnis.com/read/20261122/84/2023413/gasa-proyeksi-kerugian-akibat-scam-di-ri-tembus-rp104-triliun-2026-meningkat-112", M],
    ["GASA", "2026-04-30", "rugi_finansial_pct", 10, "% responden", "dikutip di Rangkuman Final Konsep tim (sumber GASA 2026)", M],
    ["GASA", "2026-04-30", "melapor_ke_otoritas_pct", 3, "% korban", "dikutip di Rangkuman Final Konsep tim (sumber GASA 2026)", M],
    ["GASA", "2026-04-30", "via_platform_pesan_langsung_pct", 83, "% upaya penipuan", "https://teknologi.bisnis.com/read/20261123/84/2023554/10-fakta-penipuan-digital-ri-2026-kerugian-nyaris-setara-proyek-kereta-cepat-whoosh", M],
    ["GASA", "2026-04-30", "via_whatsapp_pct", 73, "% yang terpapar", "https://katadata.co.id/digital/teknologi/6afc1ffaeca3b/kerugian-warga-ri-imbas-penipuan-rp-104-triliun-rerata-korban-rugi-rp-4-9-juta", M],
    ["GASA", "2026-04-30", "rerata_kerugian_per_korban", 4.89, "Rp juta", "https://katadata.co.id/digital/teknologi/6afc1ffaeca3b/kerugian-warga-ri-imbas-penipuan-rp-104-triliun-rerata-korban-rugi-rp-4-9-juta", M],
    ["GASA", "2026-04-30", "estimasi_kerugian_nasional", 104.3, "Rp triliun (ekstrapolasi survei)", "https://teknologi.bisnis.com/read/20261122/84/2023413/gasa-proyeksi-kerugian-akibat-scam-di-ri-tembus-rp104-triliun-2026-meningkat-112", M],
    ["GASA", "2026-04-30", "n_responden", 1160, "orang 18+", "https://teknologi.bisnis.com/read/20261122/84/2023413/gasa-proyeksi-kerugian-akibat-scam-di-ri-tembus-rp104-triliun-2026-meningkat-112", M],
    ["Komdigi-IMDI", "2025-08-31", "imdi_total", 44.53, "skor 0-100", "https://infopublik.id/kategori/siaran-pers/940595/siaran-pers-imdi-2025-naik-ke-4453-indonesia-makin-cakap-digital", M],
    ["Komdigi-IMDI", "2025-08-31", "imdi_pilar_infrastruktur", 53.06, "skor 0-100", "https://teknologi.bisnis.com/read/20251006/101/1917721/skor-digital-ri-imdi-capai-4453-infrastruktur-tertinggi-pemberdayaan-terendah", M],
    ["Komdigi-IMDI", "2025-08-31", "imdi_pilar_pemberdayaan", 34.42, "skor 0-100", "https://teknologi.bisnis.com/read/20251006/101/1917721/skor-digital-ri-imdi-capai-4453-infrastruktur-tertinggi-pemberdayaan-terendah", M],
]
write("compiled_iasc_gasa_imdi.csv", ["lembaga", "tanggal_cutoff", "indikator", "nilai", "satuan", "sumber_url", "status"], rows)
