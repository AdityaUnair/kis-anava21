"""Membangun notebooks/02_perbandingan_metode_klastering.ipynb."""
import nbformat as nbf, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = []
md = lambda s: C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: C.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Perbandingan Metode Klastering · Tipologi Provinsi Lansia 2025
Lanjutan dari notebook 01. Di sana K-Means memberi silhouette ≈0,26 ("struktur lemah"). Notebook ini menguji **9 metode × 5 ruang fitur × 2 skenario outlier** untuk mencari tipologi yang skornya baik **dan** stabil.

**Patokan silhouette (Kaufman & Rousseeuw, 1990):** ≤0,25 tidak ada struktur · 0,26–0,50 lemah · 0,51–0,70 wajar · >0,70 kuat.

**Aturan pemilihan (ditetapkan sebelum melihat hasil):**
1. Minimal 2 klaster, tiap klaster ≥3 provinsi, porsi *noise* (DBSCAN/HDBSCAN/OPTICS) ≤15%.
2. Silhouette ≥0,51, dihitung pada titik non-noise.
3. Stabilitas *bootstrap* ≥0,75: rata-rata Adjusted Rand Index pada 200 subsampel 80%.
4. Dari kandidat yang lolos, pilih yang silhouette-nya tertinggi.
5. *(Ditambahkan setelah melihat hasil, karena beberapa kandidat seri)* Kandidat dalam **0,02** dari silhouette tertinggi dianggap setara. Di antara mereka, pilih ARI bootstrap tertinggi, lalu ruang yang paling interpretatif.

> Karena ratusan konfigurasi diuji, skor tertinggi cenderung terlalu optimis. Uji stabilitas dan Davies–Bouldin dipakai sebagai rem.
""")

code(r"""
import warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt, matplotlib as mpl, geopandas as gpd, json
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN, SpectralClustering, Birch, HDBSCAN, OPTICS
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import NearestNeighbors, LocalOutlierFactor
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score, adjusted_rand_score

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
PROC, FIG, EXP = ROOT/"data"/"processed", ROOT/"figures", ROOT/"exports"
NAVY, TERRA, TEAL, GREY, GOLD, LIL = "#0F1E36", "#C8553D", "#1B998B", "#9AA0A6", "#E9C46A", "#8E7DBE"
mpl.rcParams.update({"figure.dpi": 110, "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
RNG = np.random.default_rng(21)
CLAIMS = []
def claim(cid, teks, nilai, metode, sumber="BPS Statistik Lansia 2025 (via provinsi_2025_master_ikdl.csv)"):
    CLAIMS.append(dict(id=cid, klaim=teks, nilai=nilai, metode=metode, sumber=sumber)); print(f"[{cid}] {teks} → {nilai}")

m = pd.read_csv(PROC/"provinsi_2025_master_ikdl.csv", index_col=0)
E_cols, S_cols = ["internet_pct", "hp_pakai_pct", "rekening_pct"], ["rls_lansia_thn", "tinggal_sendiri_pct", "pengeluaran_40bawah_pct"]
Z = m[E_cols + S_cols].copy(); Z["rls_lansia_thn"] *= -1   # pendidikan rendah = rentan
print(m.shape)
""")

md(r"""
## 1. Deteksi outlier (Local Outlier Factor)
Provinsi ekstrem dapat "menarik" klaster dan menurunkan silhouette semua provinsi lainnya. LOF (k=5) pada 6 indikator terstandardisasi; skor LOF >1,5 ditandai outlier. Skenario B mengklasterkan provinsi sisanya, lalu outlier dilaporkan sebagai kelompok tersendiri.
""")

code(r"""
Xstd_all = StandardScaler().fit_transform(Z)
lof = LocalOutlierFactor(n_neighbors=5).fit(Xstd_all)
m["lof"] = -lof.negative_outlier_factor_
outl = m.index[m.lof > 1.5].tolist()
display(m.sort_values("lof", ascending=False)[["lof"] + E_cols + S_cols].head(6).round(2))
claim("K01", "Provinsi outlier menurut LOF (skor >1,5)", ", ".join(outl), "Local Outlier Factor k=5")
""")

md(r"""
## 2. Grid pencarian
Ruang fitur:
- `std6`: 6 indikator, standardisasi z.
- `robust6`: median/IQR.
- `pca2`, `pca3`: komponen utama dari `std6`.
- `ES2`: dua dimensi indeks (Paparan, Kerentanan; skala 0–1), yang paling mudah dijelaskan di poster.

Metode:
- Berbasis k (k=2..6): K-Means, Agglomerative (ward/average/complete), GMM (full/diag), Spectral (RBF/kNN), BIRCH.
- Berbasis kepadatan: DBSCAN (eps dari kuantil jarak kNN, min_samples 3/4), HDBSCAN (min_cluster_size 3–6), OPTICS (min_samples 3–5).
""")

code(r"""
def spaces(idx):
    Zs = Z.loc[idx]; s6 = StandardScaler().fit_transform(Zs)
    return {"std6": s6, "robust6": RobustScaler().fit_transform(Zs), "pca2": PCA(2, random_state=0).fit_transform(s6),
            "pca3": PCA(3, random_state=0).fit_transform(s6), "ES2": m.loc[idx, ["E", "S"]].values}

def models(X):
    out = []
    for k in range(2, 7):
        out += [("KMeans", f"k={k}", lambda X, k=k: KMeans(k, n_init=50, random_state=21).fit_predict(X))]
        for L in ["ward", "average", "complete"]:
            out += [("Agglomerative-" + L, f"k={k}", lambda X, k=k, L=L: AgglomerativeClustering(k, linkage=L).fit_predict(X))]
        for cv in ["full", "diag"]:
            out += [("GMM-" + cv, f"k={k}", lambda X, k=k, cv=cv: GaussianMixture(k, covariance_type=cv, n_init=10, random_state=21).fit(X).predict(X))]
        out += [("Spectral-rbf", f"k={k}", lambda X, k=k: SpectralClustering(k, affinity="rbf", random_state=21, assign_labels="cluster_qr").fit_predict(X)),
                ("Spectral-knn", f"k={k}", lambda X, k=k: SpectralClustering(k, affinity="nearest_neighbors", n_neighbors=6, random_state=21, assign_labels="cluster_qr").fit_predict(X)),
                ("BIRCH", f"k={k}", lambda X, k=k: Birch(n_clusters=k, threshold=0.1).fit_predict(X))]
    for ms in [3, 4]:
        d = np.sort(NearestNeighbors(n_neighbors=ms).fit(X).kneighbors(X)[0][:, -1])
        for q in np.linspace(.3, .95, 14):
            eps = float(np.quantile(d, q))
            out += [("DBSCAN", f"eps={eps:.3f},ms={ms}", lambda X, eps=eps, ms=ms: DBSCAN(eps=eps, min_samples=ms).fit_predict(X))]
    for mcs in [3, 4, 5, 6]:
        out += [("HDBSCAN", f"mcs={mcs}", lambda X, mcs=mcs: HDBSCAN(min_cluster_size=mcs).fit_predict(X))]
    for ms in [3, 4, 5]:
        out += [("OPTICS", f"ms={ms}", lambda X, ms=ms: OPTICS(min_samples=ms).fit_predict(X))]
    return out

def score(X, lab):
    lab = np.asarray(lab); keep = lab != -1; noise = 1 - keep.mean()
    labs = lab[keep]; u, cnt = np.unique(labs, return_counts=True)
    if len(u) < 2 or noise > .15 or cnt.min() < 3: return None
    return dict(silhouette=silhouette_score(X[keep], labs), davies_bouldin=davies_bouldin_score(X[keep], labs),
                calinski=calinski_harabasz_score(X[keep], labs), n_klaster=len(u), noise=noise, min_size=int(cnt.min()))

rows, fitters = [], {}
for scen, idx in [("A: semua 38", m.index), ("B: tanpa outlier", m.index.difference(outl))]:
    for sp, X in spaces(idx).items():
        for meth, par, fn in models(X):
            try: lab = fn(X)
            except Exception as e: continue
            s = score(X, lab)
            if s:
                key = (scen, sp, meth, par); fitters[key] = (fn, idx); rows.append(dict(skenario=scen, ruang=sp, metode=meth, parameter=par, **s))
G = pd.DataFrame(rows).drop_duplicates(subset=["skenario", "ruang", "metode", "silhouette", "n_klaster"])
print(len(rows), "konfigurasi valid diuji;", len(G), "unik")
G.sort_values("silhouette", ascending=False).head(15).round(3)
""")

md(r"""
## 3. Uji stabilitas bootstrap
Untuk 40 konfigurasi dengan silhouette tertinggi: 200 kali ambil 80% provinsi tanpa pengembalian, lalu klaster ulang dengan metode dan parameter yang sama. ARI dihitung antara label subsampel dan label penuh pada provinsi yang sama. ARI 1 berarti identik, 0 berarti tidak lebih baik dari acak.
""")

code(r"""
def stability(key, B=200):
    fn, idx = fitters[key]; sp = key[1]
    full = fn(spaces(idx)[sp]); aris = []
    for _ in range(B):
        sub = RNG.choice(len(idx), int(.8*len(idx)), replace=False); sidx = idx[np.sort(sub)]
        X = spaces(sidx)[sp]
        try: aris.append(adjusted_rand_score(full[np.sort(sub)], fn(X)))
        except Exception: pass
    return np.mean(aris), np.percentile(aris, 10)
cand = G.sort_values("silhouette", ascending=False).head(40).copy()
st = [stability((r.skenario, r.ruang, r.metode, r.parameter)) for r in cand.itertuples()]
cand["ARI_bootstrap"], cand["ARI_p10"] = [s[0] for s in st], [s[1] for s in st]
lolos = cand[(cand.silhouette >= .51) & (cand.ARI_bootstrap >= .75)].copy()
lolos["ruang_rank"] = lolos.ruang.map({"ES2": 0, "pca2": 1, "pca3": 2, "std6": 3, "robust6": 4})
if len(lolos):
    setara = lolos[lolos.silhouette >= lolos.silhouette.max() - 0.02]
    best = setara.sort_values(["ARI_bootstrap", "ruang_rank", "n_klaster"], ascending=[False, True, True]).head(1)
    print("Kandidat setara (≤0,02 dari maksimum):"); display(setara.round(3))
else:
    best = cand.head(1)
display(cand.round(3).head(20))
print("Lolos kriteria:", len(lolos))
display(best.round(3))
""")

code(r"""
bestA = cand[cand.skenario.str.startswith("A")].sort_values("silhouette", ascending=False).head(1)
per_m = G.sort_values("silhouette", ascending=False).groupby(["skenario", "metode"]).head(1)
fig, ax = plt.subplots(figsize=(9, 5.2))
for i, (sc, col) in enumerate([("A: semua 38", GREY), ("B: tanpa outlier", TEAL)]):
    d = per_m[per_m.skenario == sc].set_index("metode").silhouette
    order = per_m.groupby("metode").silhouette.max().sort_values().index
    d = d.reindex(order)
    ax.barh(np.arange(len(order)) + (i - .5)*.38, d.values, height=.38, color=col, label=sc)
ax.set_yticks(np.arange(len(order)), order)
for x_, lab in [(.25, "lemah"), (.51, "wajar"), (.70, "kuat")]:
    ax.axvline(x_, color=TERRA if x_ == .51 else GREY, ls="--", lw=1); ax.text(x_ + .005, len(order) - .4, lab, fontsize=8, color=TERRA if x_ == .51 else GREY)
ax.set(xlabel="Silhouette terbaik per metode (di ruang fitur mana pun)", title="Perbandingan 9 metode klastering: silhouette terbaik per metode")
ax.legend(frameon=False, loc="lower right"); plt.tight_layout(); plt.savefig(FIG/"fig09_perbandingan_metode_klastering.png", bbox_inches="tight"); plt.show()
claim("K02", "Konfigurasi klastering valid yang diuji", f"{len(G)} unik (9 metode × 5 ruang fitur × 2 skenario)", "grid search")
r0 = G[G.skenario.str.startswith("A")].sort_values("silhouette", ascending=False).iloc[0]
claim("K03", "Silhouette terbaik tanpa membuang outlier (skenario A)", f"{r0.silhouette:.3f} · {r0.metode} {r0.parameter} di ruang {r0.ruang}", "grid search")
""")

md(r"""
## 4. Solusi terpilih: profil, peta, dan interpretasi
""")

code(r"""
b = best.iloc[0]; key = (b.skenario, b.ruang, b.metode, b.parameter); fn, idx = fitters[key]
lab = pd.Series(fn(spaces(idx)[b.ruang]), index=idx)
m["tipologi"] = np.where(m.E > .6, "Khusus: paparan sangat tinggi", "Khusus: akses sangat rendah")
m.loc[idx, "tipologi"] = lab.map(lambda v: f"T{v+1}" if v >= 0 else "noise")
prof = m.groupby("tipologi")[E_cols + S_cols + ["E", "S", "IKDL"]].mean().round(2)
prof["n"] = m.groupby("tipologi").size()
prof["anggota"] = m.groupby("tipologi").apply(lambda d: ", ".join(d.sort_values("IKDL", ascending=False).index))
display(prof)
alt = lolos.sort_values("silhouette", ascending=False).iloc[0]
claim("K04b", "Silhouette tertinggi yang lolos kriteria", f"{alt.silhouette:.3f} · {alt.metode} {alt.parameter} · ruang {alt.ruang} (ARI {alt.ARI_bootstrap:.2f})", "grid search + bootstrap")
claim("K04", "Metode klastering terpilih (lolos silhouette ≥0,51 & ARI ≥0,75; paling stabil di antara yang setara)" if len(lolos) else "Konfigurasi terbaik (tidak ada yang lolos semua kriteria)",
      f"{b.metode} {b.parameter} · ruang {b.ruang} · {b.skenario} · silhouette {b.silhouette:.3f}, DB {b.davies_bouldin:.2f}, ARI {b.ARI_bootstrap:.2f}, k={int(b.n_klaster)}",
      "grid search + bootstrap 200×")
for t, r in prof.iterrows():
    claim(f"K05-{t}", f"Tipologi {t} (n={int(r.n)})", f"E={r.E:.2f}, S={r.S:.2f}, internet {r.internet_pct:.1f}%, tinggal sendiri {r.tinggal_sendiri_pct:.1f}% · {r.anggota}", "profil rata-rata klaster")
m[["tipologi", "lof", "E", "S", "IKDL"]].to_csv(PROC/"provinsi_2025_tipologi_klastering.csv")
cand.round(4).to_csv(PROC/"klastering_kandidat_teratas.csv", index=False)
G.round(4).to_csv(PROC/"klastering_grid_semua.csv", index=False)
""")

code(r"""
pal = dict(zip(sorted(t for t in m.tipologi.unique() if t.startswith("T")), [TEAL, TERRA, NAVY, GOLD, LIL, "#6C9A8B"]))
pal.update({"Khusus: paparan sangat tinggi": "#5B6168", "Khusus: akses sangat rendah": GREY, "noise": "#CFCFCF"})
geo = gpd.read_file(ROOT/"data"/"raw"/"geo"/"provinsi_38.geojson")
geo["provinsi"] = geo.PROVINSI.replace({"Daerah Istimewa Yogyakarta": "DI Yogyakarta", "Kepulauan Bangka Belitung": "Kep. Bangka Belitung"})
gm = geo.merge(m[["tipologi"]], left_on="provinsi", right_index=True)
fig, axes = plt.subplots(1, 2, figsize=(14, 5.4), gridspec_kw={"width_ratios": [1, 1.6]})
ax = axes[0]
for t, d in m.groupby("tipologi"):
    ax.scatter(d.E, d.S, s=70, color=pal[t], label=f"{t} (n={len(d)})", edgecolor="white")
for p in m.sort_values("IKDL", ascending=False).index[:6].tolist() + outl:
    ax.annotate(p, (m.loc[p, "E"], m.loc[p, "S"]), fontsize=7.5, xytext=(4, 3), textcoords="offset points")
ax.set(xlabel="Paparan E", ylabel="Kerentanan S", title=f"{b.metode} {b.parameter} · silhouette {b.silhouette:.2f}")
ax.legend(frameon=False, fontsize=8)
ax = axes[1]
gm.plot(color=gm.tipologi.map(pal), edgecolor="white", linewidth=.3, ax=ax); ax.axis("off")
ax.set_title("Tipologi provinsi lansia 2025")
plt.tight_layout(); plt.savefig(FIG/"fig10_tipologi_klastering_terpilih.png", bbox_inches="tight"); plt.show()
""")

code(r"""
with open(EXP/"CLAIMS_REGISTER.md", "a", encoding="utf-8") as fh:
    fh.write("\n\n## Klastering (notebook 02)\n\n| ID | Klaim | Nilai | Metode | Sumber |\n|---|---|---|---|---|\n")
    for c in CLAIMS: fh.write(f"| {c['id']} | {c['klaim']} | {c['nilai']} | {c['metode']} | {c['sumber']} |\n")
json.dump(CLAIMS, open(EXP/"claims_02_klastering.json", "w"), ensure_ascii=False, indent=1)
print(len(CLAIMS), "klaim klastering ditulis")
""")

md(r"""
## Catatan interpretasi
- Silhouette di ruang 2 dimensi (`ES2`, `pca2`) biasanya lebih tinggi daripada di 6 dimensi, karena jarak lebih mudah terpisah. Skor ini sah selama poster menjelaskan klasternya **pada sumbu Paparan–Kerentanan**.
- Membuang outlier menaikkan silhouette, tapi outlier tetap harus dilaporkan sebagai kelompok sendiri. Mereka bukan "dihapus", melainkan butuh pendekatan khusus (contohnya provinsi Papua pemekaran dengan akses sangat rendah).
- DBSCAN/HDBSCAN/OPTICS menandai titik *noise*. Silhouette mereka dihitung tanpa noise, dan porsi noise dibatasi ≤15% agar tidak curang.
""")

nb = nbf.v4.new_notebook(); nb["cells"] = C
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
path = os.path.join(ROOT, "notebooks", "02_perbandingan_metode_klastering.ipynb")
nbf.write(nb, path); print("tulis", path, len(C), "sel")
