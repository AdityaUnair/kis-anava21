"""Ambil Google Trends (Indonesia) lewat pytrends dan simpan ke data/raw/google_trends/.

Catatan metodologi:
- Nilai Google Trends adalah indeks relatif 0–100 dalam satu permintaan (bukan jumlah pencarian).
- Kata kunci dalam satu payload dapat dibandingkan satu sama lain; antar-payload tidak.
"""
import csv, datetime, hashlib, os, time
from pytrends.request import TrendReq

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "google_trends")
MANIFEST = os.path.join(ROOT, "data", "raw", "MANIFEST.csv")
TF = "2021-01-01 2026-12-01"

JOBS = [
    ("trends_ai_scam_terms_monthly.csv", ["deepfake", "suara AI", "video AI", "penipuan online"], "time"),
    ("trends_modus_terms_monthly.csv", ["telepon penipuan", "penipuan investasi", "cek fakta", "video palsu"], "time"),
    ("trends_deepfake_by_province.csv", ["deepfake"], "region"),
    ("trends_penipuan_online_by_province.csv", ["penipuan online"], "region"),
]


def log(path, kw, how):
    b = open(path, "rb").read()
    new = not os.path.exists(MANIFEST)
    with open(MANIFEST, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "source_page", "download_url", "downloaded_at", "bytes", "sha256", "keterangan"])
        w.writerow([os.path.relpath(path, ROOT), "https://trends.google.com/trends/explore?geo=ID",
                    f"pytrends {how} geo=ID timeframe={TF} kw={kw}",
                    datetime.datetime.now().isoformat(timespec="seconds"), len(b), hashlib.sha256(b).hexdigest(),
                    "Google Trends indeks relatif 0-100"])


def main():
    os.makedirs(OUT, exist_ok=True)
    py = TrendReq(hl="id-ID", tz=-420, timeout=(10, 30))
    for fn, kw, how in JOBS:
        py.build_payload(kw, timeframe=TF, geo="ID")
        if how == "time":
            df = py.interest_over_time()
        else:
            df = py.interest_by_region(resolution="REGION", inc_low_vol=True, inc_geo_code=True)
        path = os.path.join(OUT, fn)
        df.to_csv(path)
        log(path, kw, how)
        print(fn, df.shape)
        time.sleep(8)


if __name__ == "__main__":
    main()
