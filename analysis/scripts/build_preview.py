"""Bangun halaman preview analisis (preview/index.html + preview/figures/*.png) dari hasil notebook."""
import csv, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), "preview")
os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)
for f in os.listdir(os.path.join(ROOT, "figures")):
    if f.endswith(".png"):
        shutil.copy(os.path.join(ROOT, "figures", f), os.path.join(OUT, "figures", f))

claims = json.load(open(os.path.join(ROOT, "exports", "claims.json"), encoding="utf-8"))
k2 = os.path.join(ROOT, "exports", "claims_02_klastering.json")
if os.path.exists(k2): claims += json.load(open(k2, encoding="utf-8"))
k3 = os.path.join(ROOT, "exports", "claims_03_forecast.json")
if os.path.exists(k3): claims += json.load(open(k3, encoding="utf-8"))
top = list(csv.DictReader(open(os.path.join(ROOT, "data", "processed", "provinsi_2025_master_ikdl.csv"), encoding="utf-8")))[:10]
top = [dict(p=r["provinsi"], ikdl=float(r["IKDL"]), lo=int(float(r["rank_p05"])), hi=int(float(r["rank_p95"])),
            pt=float(r["p_top10"]), net=float(r["internet_pct"]), rek=float(r["rekening_pct"]),
            sen=float(r["tinggal_sendiri_pct"]), rls=float(r["rls_lansia_thn"]), mis=float(r["pengeluaran_40bawah_pct"])) for r in top]
man = list(csv.DictReader(open(os.path.join(ROOT, "data", "raw", "MANIFEST.csv"), encoding="utf-8")))
man = [dict(f=m["file"].replace("data/raw/", ""), k=m["keterangan"], b=int(m["bytes"])) for m in man]

tpl = open(os.path.join(ROOT, "scripts", "preview_template.html"), encoding="utf-8").read()
html = (tpl.replace("/*CLAIMS*/[]", json.dumps(claims, ensure_ascii=False))
           .replace("/*TOP*/[]", json.dumps(top, ensure_ascii=False))
           .replace("/*MAN*/[]", json.dumps(man, ensure_ascii=False)))
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)
print("tulis", OUT, len(claims), "klaim", len(top), "provinsi", len(man), "file")
