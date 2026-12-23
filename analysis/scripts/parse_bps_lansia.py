"""Parser tabel provinsi dari teks publikasi BPS "Statistik Penduduk Lanjut Usia".

Input : data/interim/text/lansia_<tahun>.txt  (hasil scripts/pdf2txt.py)
Output: data/processed/bps_lansia_provinsi_long.csv
        kolom: tahun, kode_prov, provinsi, indikator, nilai, flag_hati_hati, sumber_tabel

Aturan angka BPS:
- desimal pakai koma, 2 angka di belakang koma;
- angka dengan 3 digit desimal (mis. "0,481") = nilai 0,48 + superskrip "1"
  (catatan "perlu kehati-hatian dalam menggunakan hasil estimasi");
- "NA", "-", "–", "−" = tidak tersedia.
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "data", "interim", "text")
OUT = os.path.join(ROOT, "data", "processed", "bps_lansia_provinsi_long.csv")

PROV = [  # kode BPS, nama baku
    (11, "Aceh"), (12, "Sumatera Utara"), (13, "Sumatera Barat"), (14, "Riau"), (15, "Jambi"),
    (16, "Sumatera Selatan"), (17, "Bengkulu"), (18, "Lampung"), (19, "Kep. Bangka Belitung"),
    (21, "Kepulauan Riau"), (31, "DKI Jakarta"), (32, "Jawa Barat"), (33, "Jawa Tengah"),
    (34, "DI Yogyakarta"), (35, "Jawa Timur"), (36, "Banten"), (51, "Bali"),
    (52, "Nusa Tenggara Barat"), (53, "Nusa Tenggara Timur"), (61, "Kalimantan Barat"),
    (62, "Kalimantan Tengah"), (63, "Kalimantan Selatan"), (64, "Kalimantan Timur"),
    (65, "Kalimantan Utara"), (71, "Sulawesi Utara"), (72, "Sulawesi Tengah"),
    (73, "Sulawesi Selatan"), (74, "Sulawesi Tenggara"), (75, "Gorontalo"), (76, "Sulawesi Barat"),
    (81, "Maluku"), (82, "Maluku Utara"), (91, "Papua Barat"), (92, "Papua Barat Daya"),
    (94, "Papua"), (95, "Papua Selatan"), (96, "Papua Tengah"), (97, "Papua Pegunungan"),
    (0, "Indonesia"),
]
ALIAS = {"Kep. Bangka Bellitung": "Kep. Bangka Belitung", "Kep. Riau": "Kepulauan Riau", "Kepulauan Bangka Belitung": "Kep. Bangka Belitung",
         "D.I. Yogyakarta": "DI Yogyakarta", "DI. Yogyakarta": "DI Yogyakarta"}
# urutkan nama terpanjang dulu agar "Papua Barat Daya" tidak tertangkap sebagai "Papua Barat"
NAMES = sorted([n for _, n in PROV] + list(ALIAS), key=len, reverse=True)
CODE = {n: c for c, n in PROV}
NUM = r"(?:\d{1,3},\d{2,3}|NA|\.\.\.|-|–|−)"


def parse_val(tok):
    if tok in ("NA", "...", "-", "–", "−"):
        return None, 0
    ip, dp = tok.split(",")
    flag = 0
    if len(dp) == 3:  # superskrip 1
        dp, flag = dp[:2], 1
    return float(f"{ip}.{dp}"), flag


def rows_after(lines, start, ncols, max_lines=140):
    """Ambil baris provinsi setelah baris `start` sampai 'Indonesia' ditemukan."""
    out = {}
    for ln in lines[start:start + max_lines]:
        s = re.sub(r"^\s*\d{2}\.?\s+", "", ln.strip())  # buang kode provinsi di depan (format 2021)
        for nm in NAMES:
            if s.startswith(nm + " ") or s == nm:
                rest = s[len(nm):]
                toks = re.findall(NUM, rest)
                if len(toks) >= ncols:
                    out[ALIAS.get(nm, nm)] = [parse_val(t) for t in toks[:ncols]]
                break
        if "Indonesia" in out:
            break
    return out


def find(lines, pattern, nth=-1):
    idx = [i for i, l in enumerate(lines) if re.search(pattern, l)]
    if not idx:
        raise ValueError(f"tidak ketemu: {pattern}")
    return idx[nth]


# (tahun, regex judul tabel, jumlah kolom angka, {indikator: indeks kolom}, label tabel)
SPECS = [
    # --- akses internet lansia, total per provinsi ---
    (2021, r"^Tabel 4\.8\s", 4, {"internet_pct": 3, "hp_pakai_pct": 1}, "Tabel 4.8 (2021)"),
    (2022, r"^Tabel 3\.10\.\s*Persentase Lansia yang Mengakses Internet", 5,
     {"internet_pct": 4, "internet_kota_pct": 2, "internet_desa_pct": 3, "internet_lk_pct": 0, "internet_pr_pct": 1}, "Tabel 3.10 (2022)"),
    (2023, r"^Tabel 3\.10\s+Persentase Lansia yang Mengakses Internet", 5,
     {"internet_pct": 4, "internet_kota_pct": 2, "internet_desa_pct": 3, "internet_lk_pct": 0, "internet_pr_pct": 1}, "Tabel 3.10 (2023)"),
    (2024, r"^Tabel 3\.9\s+Persentase Lansia yang Mengakses Internet", 5,
     {"internet_pct": 4, "internet_kota_pct": 2, "internet_desa_pct": 3, "internet_lk_pct": 0, "internet_pr_pct": 1}, "Tabel 3.9 (2024)"),
    (2025, r"^Tabel 3\.9\s+Persentase Lansia yang Mengakses Internet", 5,
     {"internet_pct": 4, "internet_kota_pct": 2, "internet_desa_pct": 3, "internet_lk_pct": 0, "internet_pr_pct": 1}, "Tabel 3.9 (2025)"),
    # --- indikator 2025 lainnya ---
    (2025, r"^Tabel 2\.7 Persentase Lansia Menurut Provinsi", 3, {"lansia_pct_penduduk": 2}, "Tabel 2.7 (2025)"),
    (2025, r"^Tabel 2\.11\s+Persentase Lansia Menurut Provinsi dan Status Tinggal", 5,
     {"tinggal_sendiri_pct": 0, "tinggal_pasangan_pct": 1}, "Tabel 2.11 (2025)"),
    (2025, r"^Tabel 3\.7\s+Rata-Rata Lama Sekolah Lansia", 5, {"rls_lansia_thn": 4}, "Tabel 3.7 (2025)"),
    (2025, r"^Tabel 3\.8\s+Persentase Lansia yang Menggunakan Telepon Seluler", 5, {"hp_pakai_pct": 4}, "Tabel 3.8 (2025)"),
    (2025, r"^Lanjutan Tabel 3\.13", 12, {"internet_lb": 9, "internet_ub": 10, "internet_rse": 11}, "Tabel 3.13 (2025)"),
    (2025, r"^Tabel 6\.13 Persentase Lansia Menurut Provinsi dan Distribusi", 4, {"pengeluaran_40bawah_pct": 0}, "Tabel 6.13 (2025)"),
    (2025, r"^Tabel 6\.14\s+Persentase Lansia yang Memiliki Rekening", 5,
     {"rekening_pct": 4, "rekening_kota_pct": 0, "rekening_desa_pct": 1}, "Tabel 6.14 (2025)"),
    (2025, r"^Tabel 6\.18 Persentase Lansia yang Pernah Menjadi Korban", 1, {"korban_kejahatan_pct": 0}, "Tabel 6.18 (2025)"),
    ("telekom_2025", r"^8 Persentase Penduduk yang Mengakses Internet di Daerah Perkotaan Menurut", 4,
     {"internet_penduduk_kota_pct@2022": 0, "internet_penduduk_kota_pct@2023": 1, "internet_penduduk_kota_pct@2024": 2,
      "internet_penduduk_kota_pct@2025": 3}, "Lampiran 8 Statistik Telekomunikasi 2025"),
    ("telekom_2025", r"^9 Persentase Penduduk yang Mengakses Internet di Daerah Perdesaan Menurut", 4,
     {"internet_penduduk_desa_pct@2022": 0, "internet_penduduk_desa_pct@2023": 1, "internet_penduduk_desa_pct@2024": 2,
      "internet_penduduk_desa_pct@2025": 3}, "Lampiran 9 Statistik Telekomunikasi 2025"),
    ("telekom_2025", r"^10 Persentase Penduduk yang Mengakses Internet Menurut Provinsi, 2022", 4,
     {"internet_penduduk_pct@2022": 0, "internet_penduduk_pct@2023": 1, "internet_penduduk_pct@2024": 2,
      "internet_penduduk_pct@2025": 3}, "Lampiran 10 Statistik Telekomunikasi 2025"),
    (2025, r"^Tabel 6\.24\s+Sampling Error Persentase Lansia yang Pernah Menjadi Korban", 4,
     {"korban_kejahatan_rse": 3}, "Tabel 6.24 (2025)"),
]


def main():
    recs = []
    for year, pat, ncol, cols, label in SPECS:
        fname = year if isinstance(year, str) else f"lansia_{year}"
        lines = open(os.path.join(TXT, f"{fname}.txt"), encoding="utf-8").read().splitlines()
        i = find(lines, pat)
        rows = rows_after(lines, i, ncol)
        if len(rows) < 30:
            print(f"PERINGATAN {label}: hanya {len(rows)} baris", file=sys.stderr)
        for prov, vals in rows.items():
            for ind, j in cols.items():
                v, fl = vals[j]
                yr = year
                if "@" in ind:
                    ind, yr = ind.split("@"); yr = int(yr)
                recs.append([yr, CODE[prov], prov, ind, v, fl, label])
        print(f"{label:22s} {len(rows):2d} baris")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tahun", "kode_prov", "provinsi", "indikator", "nilai", "flag_hati_hati", "sumber_tabel"])
        w.writerows(recs)
    print("tulis", OUT, len(recs), "baris")


if __name__ == "__main__":
    main()
