"""Unduh satu file sumber dan catat ke data/raw/MANIFEST.csv.

Pemakaian:
  python -I scripts/download.py <url> <path_tujuan_relatif_ke_analysis> "<keterangan>" [--bps-page]

--bps-page : URL adalah halaman publikasi BPS; skrip mencari tautan
             webapi.bps.go.id/download.php di halaman itu lalu mengunduh PDF-nya.
"""
import csv, datetime, hashlib, os, re, sys
import requests

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124 Safari/537.36")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "data", "raw", "MANIFEST.csv")


def main():
    url, dest, note = sys.argv[1], sys.argv[2], sys.argv[3]
    bps = "--bps-page" in sys.argv
    s = requests.Session(); s.headers["User-Agent"] = UA
    page = url
    if bps:
        html = s.get(url, timeout=60).text
        m = re.search(r"https://webapi\.bps\.go\.id/download\.php\?f=[A-Za-z0-9_\-]+", html)
        if not m:
            sys.exit("tautan unduh BPS tidak ditemukan")
        url = m.group(0)
    r = s.get(url, timeout=300)
    r.raise_for_status()
    path = os.path.join(ROOT, dest)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(r.content)
    sha = hashlib.sha256(r.content).hexdigest()
    new = not os.path.exists(MANIFEST)
    with open(MANIFEST, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "source_page", "download_url", "downloaded_at", "bytes", "sha256", "keterangan"])
        w.writerow([dest, page, url if not bps else "webapi.bps.go.id/download.php (tautan sesi dari halaman publikasi)",
                    datetime.datetime.now().isoformat(timespec="seconds"), len(r.content), sha, note])
    print(dest, len(r.content), r.headers.get("content-type"))


if __name__ == "__main__":
    main()
