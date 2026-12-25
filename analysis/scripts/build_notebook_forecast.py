"""Membangun notebooks/03_forecasting_internet_2045.ipynb."""
import nbformat as nbf, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = []
md = lambda s: C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: C.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Forecasting Akses Internet Indonesia 2026–2045
**Sumber utama:** BPS, *Statistik Telekomunikasi Indonesia 2025* (Susenas 2022–2025). Ini file yang sama dengan `BPS0000-statistik_telekomunikasi_indonesia_2025.pdf`, SHA-256 identik.

**Variabel yang dipilih dan alasannya**
| Variabel | Data | Kenapa relevan untuk topik |
|---|---|---|
| % penduduk 5+ yang mengakses internet, nasional | Gambar 10 / Lampiran 10, 2022–2025 | Indikator utama transformasi digital |
| idem, perkotaan vs perdesaan | Lampiran 8 & 9, 2022–2025 | Tema *inclusive*: kapan kesenjangan menutup |
| idem, per provinsi (38) | Lampiran 10, 2022–2025 | Provinsi mana yang tertinggal sampai 2045; juga bahan backtest |
| *Pembanding:* % lansia 60+ mengakses internet | BPS Statistik Lansia 2021–2025 (**di luar PDF ini**) | Inti topik: apakah lansia ikut sampai 2045 |

**Data historis yang dipakai:** 2022, 2023, 2024, 2025, yaitu semua tahun ≤2026 yang tersedia di PDF. Data Susenas 2026 baru terbit Agustus 2027.

## Pendekatan
Dengan hanya 4 titik data, tren garis lurus akan menembus 100% sebelum 2045. Akses internet adalah proses **difusi** yang melambat saat mendekati jenuh, jadi modelnya berbentuk kurva-S dengan **batas atas K**:
- **Logistik:** logit(y/K) = a + b·t, diestimasi dengan OLS.
- **Gompertz:** −ln(−ln(y/K)) = a + b·t, juga OLS. Kurvanya melambat lebih awal daripada logistik.
- **Pembanding:** linear (OLS, dipotong di 100) dan *random walk with drift*.

**Batas atas K tidak diketahui**, jadi diperlakukan sebagai skenario 92–99%:
- Batas bawah 92: provinsi tertinggi 2025 sudah 91,3% (Kepulauan Riau).
- Batas atas 99: penduduk 5+ mencakup anak 5–12 tahun dan lansia sangat tua, sehingga 100% hampir mustahil.

**Validasi:**
1. Backtest pada 32 provinsi berbatas tetap: latih 2022–2024, tebak 2025 (horizon 1), lalu latih 2022–2023, tebak 2025 (horizon 2).
2. Hasil backtest dipakai sebagai bobot ensemble logistik/Gompertz.
3. Ketidakpastian dihitung dengan Monte Carlo 5.000 kali: K ~ Uniform(92, 99), model ~ bobot backtest, dan parameter ~ t-multivariat dari OLS (df = n − 2).

> **Peringatan jujur:** proyeksi 20 tahun dari 4 titik adalah *skenario berbasis model*, bukan ramalan pasti. Yang paling bisa dipercaya adalah arah dan urutan, misalnya perdesaan menyusul kota dan provinsi mana yang paling lambat. Angka 2045 harus selalu ditulis bersama rentangnya.
""")

code(r"""
import warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt, matplotlib as mpl, statsmodels.api as sm, json, re
from scipy import stats
ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
PROC, FIG, EXP = ROOT/"data"/"processed", ROOT/"figures", ROOT/"exports"
NAVY, TERRA, TEAL, GREY, GOLD = "#0F1E36", "#C8553D", "#1B998B", "#9AA0A6", "#E9C46A"
mpl.rcParams.update({"figure.dpi": 110, "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
RNG = np.random.default_rng(2045)
H = np.arange(2026, 2046)
K_LO, K_BASE, K_HI = 92.0, 96.0, 99.0
CLAIMS = []
def claim(cid, teks, nilai, metode, sumber="BPS Statistik Telekomunikasi Indonesia 2025 (Lampiran 8–10)"):
    CLAIMS.append(dict(id=cid, klaim=teks, nilai=nilai, metode=metode, sumber=sumber)); print(f"[{cid}] {teks} → {nilai}")

long = pd.read_csv(PROC/"bps_lansia_provinsi_long.csv")
def wide(ind): return long[long.indikator == ind].pivot(index="provinsi", columns="tahun", values="nilai")
pen, kota, desa = wide("internet_penduduk_pct"), wide("internet_penduduk_kota_pct"), wide("internet_penduduk_desa_pct")
lan = wide("internet_pct").loc["Indonesia"]
nat = pd.DataFrame({"Nasional": pen.loc["Indonesia"], "Perkotaan": kota.loc["Indonesia"], "Perdesaan": desa.loc["Indonesia"]})
display(nat); print("Lansia 60+ (BPS Lansia):", lan.round(2).to_dict())
""")

md(r"""
## 1. Model dan fungsi bantu
""")

code(r"""
TR = {"logistik": (lambda y, K: np.log((y/K)/(1-y/K)), lambda z, K: K/(1+np.exp(-z))),
      "gompertz": (lambda y, K: -np.log(-np.log(y/K)), lambda z, K: K*np.exp(-np.exp(-z)))}

def fit(years, y, model, K=K_BASE, t0=2022):
    t = np.asarray(years, float) - t0; y = np.asarray(y, float)
    if model in TR:
        z = TR[model][0](np.minimum(y, K - 1e-6), K); X = sm.add_constant(t)
        r = sm.OLS(z, X).fit(); return dict(model=model, K=K, t0=t0, params=r.params, cov=r.cov_params(), df=max(len(y)-2, 1), sigma=np.sqrt(r.scale) if len(y) > 2 else 0.0)
    if model == "linear":
        r = sm.OLS(y, sm.add_constant(t)).fit(); return dict(model=model, t0=t0, params=r.params)
    if model == "drift":
        return dict(model=model, t0=t0, last=(years[-1], y[-1]), slope=(y[-1]-y[0])/(years[-1]-years[0]))

def predict(m, years, params=None, K=None):
    t = np.asarray(years, float) - m["t0"]
    if m["model"] in TR:
        p = m["params"] if params is None else params; K = m["K"] if K is None else K
        return TR[m["model"]][1](p[0] + p[1]*t, K)
    if m["model"] == "linear": return np.clip(m["params"][0] + m["params"][1]*t, 0, 100)
    if m["model"] == "drift": return np.clip(m["last"][1] + m["slope"]*(np.asarray(years) - m["last"][0]), 0, 100)
""")

md(r"""
## 2. Backtest pada 32 provinsi berbatas tetap
Setiap provinsi dengan data lengkap 2022–2025 dipakai sebagai "uji coba". Model dilatih tanpa 2025, lalu tebakannya dibandingkan dengan nilai 2025 yang sebenarnya.
""")

code(r"""
BREAK = ["Papua", "Papua Barat"]   # batas wilayah berubah karena pemekaran: 2022–2023 ≠ wilayah 2024–2025
P34 = pen.drop(index=["Indonesia"] + BREAK).dropna()
cands = [("linear", None), ("drift", None)] + [(m, K) for m in ["logistik", "gompertz"] for K in [K_LO, K_BASE, K_HI]]
rows = []
for horizon, train in [(1, [2022, 2023, 2024]), (2, [2022, 2023])]:
    for name, K in cands:
        err = []
        for p, r in P34.iterrows():
            y = r[train].values
            if K is not None and y.max() >= K: continue
            m = fit(train, y, name, K if K else K_BASE)
            err.append(predict(m, [2025])[0] - r[2025])
        err = np.array(err)
        rows.append(dict(horizon=horizon, model=name if K is None else f"{name} K={K:.0f}", n=len(err),
                         MAE=np.abs(err).mean(), RMSE=np.sqrt((err**2).mean()), bias=err.mean()))
bt = pd.DataFrame(rows); display(bt.round(3))
h1 = bt[bt.horizon == 1].set_index("model")
w_log = 1/h1.loc[f"logistik K={K_BASE:.0f}", "RMSE"]**2; w_gom = 1/h1.loc[f"gompertz K={K_BASE:.0f}", "RMSE"]**2
W = {"logistik": w_log/(w_log+w_gom), "gompertz": w_gom/(w_log+w_gom)}
b2 = bt[bt.horizon == 2].set_index("model")
claim("F01", "Backtest 32 provinsi berbatas tetap, horizon 1 (latih 2022–2024, tebak 2025)", f"semua model setara: MAE {h1.MAE.min():.2f}–{h1.MAE.max():.2f} poin, RMSE {h1.RMSE.min():.2f}–{h1.RMSE.max():.2f}; MAE terkecil {h1.MAE.idxmin()}, RMSE terkecil {h1.RMSE.idxmin()}", "backtest out-of-sample")
claim("F02", "Backtest horizon 2 (latih 2022–2023, tebak 2025)", f"MAE {b2.MAE.min():.2f}–{b2.MAE.max():.2f} poin; semua model menebak terlalu rendah (bias {b2.bias.max():+.2f} s.d. {b2.bias.min():+.2f}) karena lonjakan 2025, sehingga proyeksi cenderung konservatif", "backtest out-of-sample")
lin_nat = fit(yrs_ := [2022, 2023, 2024, 2025], pen.loc["Indonesia", yrs_].values, "linear")
yr100 = 2022 + (100 - lin_nat["params"][0]) / lin_nat["params"][1]
claim("F14", "Kenapa tidak pakai garis lurus untuk 2045", f"tren linear nasional ({lin_nat['params'][1]:.2f} poin/tahun) menembus 100% sekitar {yr100:.0f}, mustahil secara logis", "OLS linear 2022–2025")
claim("F03", "Bobot ensemble dari backtest", f"logistik {W['logistik']:.2f} · Gompertz {W['gompertz']:.2f}", "inverse-MSE pada K=96")

fig, ax = plt.subplots(figsize=(8, 3.8))
d = bt.pivot(index="model", columns="horizon", values="MAE").sort_values(1)
y_ = np.arange(len(d))
ax.barh(y_ - .2, d[1], .4, color=NAVY, label="Horizon 1 tahun"); ax.barh(y_ + .2, d[2], .4, color=TERRA, label="Horizon 2 tahun")
ax.set_yticks(y_, d.index); ax.set_xlabel("MAE (poin persen) saat menebak 2025, 32 provinsi"); ax.legend(frameon=False)
ax.set_title("Backtest: model kurva-S vs garis lurus"); plt.tight_layout(); plt.savefig(FIG/"fig14_backtest_forecast.png", bbox_inches="tight"); plt.show()
""")

md(r"""
## 3. Proyeksi nasional, perkotaan, dan perdesaan (Monte Carlo)
""")

code(r"""
NSIM = 5000; KS = np.round(np.linspace(K_LO, K_HI, 15), 2)
# common random numbers: skenario K dan pilihan model SAMA untuk semua seri di setiap putaran,
# sehingga selisih kota–desa dan rasio lansia/nasional dibandingkan dalam skenario yang sama
CRN_M = RNG.choice(list(W), size=NSIM, p=list(W.values())); CRN_K = RNG.integers(0, len(KS), NSIM); CRN_U = RNG.uniform(size=NSIM)
def simulate(years, y, n=NSIM, t0=None):
    t0 = years[0] if t0 is None else t0; out = np.empty((n, len(H)))
    fits = {(mname, K): fit(years, y, mname, K, t0) for mname in TR for K in KS}
    for i in range(n):
        mname, K = CRN_M[i], KS[CRN_K[i]]; m = fits[(mname, K)]
        z = RNG.multivariate_normal(np.zeros(2), m["cov"]) * np.sqrt(m["df"]/stats.chi2.ppf(max(CRN_U[i], 1e-6), m["df"]))
        out[i] = predict(m, H, params=m["params"] + z)
    q = np.percentile(out, [2.5, 10, 50, 90, 97.5], axis=0)
    return pd.DataFrame(q.T, index=H, columns=["p2.5", "p10", "median", "p90", "p97.5"]), out
yrs = [2022, 2023, 2024, 2025]
FC = {}; SIMS = {}
for col in nat.columns:
    FC[col], SIMS[col] = simulate(yrs, nat[col].values)
FC["Lansia 60+"], SIMS["Lansia 60+"] = simulate([2021, 2022, 2023, 2024, 2025], lan.values)
tab = pd.concat({k: v for k, v in FC.items()}, axis=1)
display(tab.loc[[2026, 2030, 2035, 2040, 2045]].round(1))
tab.round(2).to_csv(PROC/"forecast_internet_2026_2045.csv")

def year_reach(sim, thr):
    hit = (sim >= thr); first = np.where(hit.any(1), H[np.argmax(hit, 1)], 9999)
    return np.percentile(first, [10, 50, 90])
for col in ["Nasional", "Perkotaan", "Perdesaan", "Lansia 60+"]:
    f = FC[col]
    claim(f"F04-{col}", f"Proyeksi akses internet {col} (median [80%])",
          f"2030: {f.loc[2030,'median']:.1f}% [{f.loc[2030,'p10']:.1f}–{f.loc[2030,'p90']:.1f}] · 2045: {f.loc[2045,'median']:.1f}% [{f.loc[2045,'p10']:.1f}–{f.loc[2045,'p90']:.1f}]",
          "ensemble logistik+Gompertz, Monte Carlo 5.000×", "BPS Statistik Lansia 2021–2025" if col.startswith("Lansia") else "BPS Statistik Telekomunikasi 2025")
r90 = year_reach(SIMS["Nasional"], 90)
claim("F05", "Tahun akses internet nasional (5+) menembus 90%", f"median {int(r90[1])} (80%: {int(r90[0])}–{'setelah 2045' if r90[2] == 9999 else int(r90[2])})", "Monte Carlo")
gap = SIMS["Perkotaan"] - SIMS["Perdesaan"]
g = np.percentile(gap, [10, 50, 90], axis=0); gi = {y: i for i, y in enumerate(H)}
claim("F06", "Kesenjangan perkotaan–perdesaan (poin, skenario K & model sama)", f"2025: {nat.loc[2025,'Perkotaan']-nat.loc[2025,'Perdesaan']:.1f} → 2030: {g[1][gi[2030]]:.1f} → 2045: {g[1][gi[2045]]:.1f} (80% 2045: {g[0][gi[2045]]:.1f}–{g[2][gi[2045]]:.1f})", "selisih simulasi berpasangan")
rd = year_reach(SIMS["Perdesaan"], nat.loc[2025, "Perkotaan"])
claim("F07", "Tahun perdesaan menyamai level perkotaan 2025 (82,7%)", f"median {int(rd[1])} (80%: {int(rd[0])}–{int(rd[2])})", "Monte Carlo")
ratio = SIMS["Lansia 60+"] / SIMS["Nasional"]; rr = np.percentile(ratio, [10, 50, 90], axis=0)
claim("F08", "Rasio akses lansia 60+ terhadap penduduk 5+", f"2025: {lan[2025]/nat.loc[2025,'Nasional']:.2f} → 2035: {rr[1][gi[2035]]:.2f} → 2045: {rr[1][gi[2045]]:.2f} (80% 2045: {rr[0][gi[2045]]:.2f}–{rr[2][gi[2045]]:.2f})", "rasio dalam skenario K & model yang sama", "BPS Statistik Lansia + Statistik Telekomunikasi")
l50 = year_reach(SIMS["Lansia 60+"], 50)
claim("F09", "Tahun separuh lansia 60+ online", f"median {int(l50[1])} (80%: {int(l50[0])}–{int(l50[2])})", "Monte Carlo", "BPS Statistik Lansia 2021–2025")
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.15, 1]})
ax = axes[0]
for col, c in [("Perkotaan", NAVY), ("Nasional", TEAL), ("Perdesaan", TERRA)]:
    f = FC[col]
    ax.fill_between(H, f["p10"], f["p90"], color=c, alpha=.16, lw=0)
    ax.plot(H, f["median"], color=c, lw=2, ls="--"); ax.plot(nat.index, nat[col], "o-", color=c, lw=2.5, label=col)
    off = {"Perkotaan": 9, "Nasional": 0, "Perdesaan": -9}[col]
    ax.annotate(f"{col} {f.loc[2045,'median']:.0f}%", (2045, f.loc[2045, "median"]), xytext=(5, off), textcoords="offset points", va="center", color=c, fontweight="bold", fontsize=8.5)
ax.axhline(90, color=GREY, lw=1, ls=":"); ax.text(2022.2, 90.8, "90%", color=GREY, fontsize=9)
ax.set(xlim=(2021.5, 2050), ylim=(50, 100), ylabel="% penduduk 5+ mengakses internet", title="Penduduk: perdesaan terus mengejar kota")
ax.legend(frameon=False, loc="lower right")
ax = axes[1]
for col, c in [("Nasional", TEAL), ("Lansia 60+", TERRA)]:
    f = FC[col]; obs = nat["Nasional"] if col == "Nasional" else lan
    ax.fill_between(H, f["p10"], f["p90"], color=c, alpha=.16, lw=0); ax.fill_between(H, f["p2.5"], f["p97.5"], color=c, alpha=.07, lw=0)
    ax.plot(H, f["median"], color=c, lw=2, ls="--"); ax.plot(obs.index, obs.values, "o-", color=c, lw=2.5, label=col)
    ax.annotate(f"{f.loc[2045,'median']:.0f}%", (2045, f.loc[2045, "median"]), xytext=(5, 0), textcoords="offset points", va="center", color=c, fontweight="bold")
ax.set(xlim=(2020.5, 2047.5), ylim=(0, 100), title="Lansia 60+ vs penduduk 5+ (pita: 80% dan 95%)")
ax.legend(frameon=False, loc="lower right")
for a in axes: a.axvline(2025.5, color=GREY, lw=.8); a.text(2025.7, 3 if a is axes[1] else 52, "proyeksi →", fontsize=8, color=GREY)
fig.suptitle("Proyeksi akses internet 2026–2045 (ensemble kurva-S, Monte Carlo 5.000×)", fontweight="bold")
plt.tight_layout(); plt.savefig(FIG/"fig11_forecast_internet_2045.png", bbox_inches="tight"); plt.show()
""")

md(r"""
## 4. Proyeksi per provinsi
Setiap provinsi diproyeksikan dengan ensemble logistik+Gompertz pada K = 96. **Papua dan Papua Barat** punya *structural break*: data 2022–2023 masih mencakup wilayah sebelum pemekaran (Papua 26–30% lalu 62–65% setelah dipecah), jadi keduanya hanya memakai 2024–2025 dan diperlakukan seperti provinsi pemekaran. Backtest juga memakai 32 provinsi berbatas tetap. Rentangnya diambil dari skenario K = 92 dan K = 99.
- Enam provinsi Papua (empat pemekaran baru ditambah Papua dan Papua Barat) hanya punya 2 titik data yang sebanding (2024–2025). Laju dari satu tahun terlalu bising (Papua Pegunungan melompat dari 6,8% ke 15,4%), jadi provinsi ini memakai **laju median 32 provinsi berbatas tetap** dengan titik awal di nilai 2025 masing-masing. Hasil dari laju sendiri tetap ditampilkan sebagai pembanding, dan provinsi ini diberi tanda ⚠.
- Kalimantan Utara datar pada 2022–2024 lalu baru melonjak pada 2025. Model membaca lajunya sebagai lambat, sehingga proyeksinya ikut rendah. Kalau lonjakan 2025 berlanjut, proyeksi ini terlalu rendah.
""")

code(r"""
def ens(years, y, K):
    ms = [fit(years, y, m, K, years[0]) for m in TR]
    return sum(W[m["model"]]*predict(m, H) for m in ms)
# laju (slope) median dari 32 provinsi berbatas tetap, per model dan K, untuk provinsi yang hanya punya 2 titik
POOL = {(mname, K): np.median([fit([2022, 2023, 2024, 2025], r.values, mname, K)["params"][1] for _, r in P34.iterrows() if r.max() < K])
        for mname in TR for K in [K_LO, K_BASE, K_HI]}
def ens_pooled(y2025, K):
    out = 0
    for mname in TR:
        b = POOL[(mname, K)]; z25 = TR[mname][0](y2025, K)
        out = out + W[mname]*TR[mname][1](z25 + b*(H - 2025), K)
    return out
rows = []
for p, r in pen.drop(index="Indonesia").iterrows():
    r = r.dropna()
    if p in BREAK: r = r[r.index >= 2024]
    yy = list(r.index.astype(int)); v = r.values
    out = {}
    for lab, K in [("lo", K_LO), ("base", K_BASE), ("hi", K_HI)]:
        if v.max() >= K: out[lab] = np.full(len(H), np.nan); continue
        out[lab] = ens(yy, v, K) if len(v) >= 4 else ens_pooled(v[-1], K)
    own2045 = ens(yy, v, K_BASE)[-1] if len(v) < 4 else np.nan
    b = out["base"]; first90 = H[np.argmax(b >= 90)] if (b >= 90).any() else None
    rows.append(dict(provinsi=p, n_titik=len(v), v2025=v[-1], f2030=b[H == 2030][0], f2035=b[H == 2035][0], f2045=b[H == 2045][0],
                     f2045_K92=out["lo"][-1], f2045_K99=out["hi"][-1], tahun_90=first90, f2045_laju_sendiri=own2045))
PR = pd.DataFrame(rows).set_index("provinsi").sort_values("f2045")
PR.round(1).to_csv(PROC/"forecast_internet_provinsi_2045.csv")
display(PR.round(1).head(8)); display(PR.round(1).tail(5))
n90_2030 = (PR.f2030 >= 90).sum(); n90_2045 = (PR.f2045 >= 90).sum()
cv25 = PR.v2025.std()/PR.v2025.mean(); cv45 = PR.f2045.std()/PR.f2045.mean()
low = PR.head(5)
claim("F10", "Provinsi ≥90% akses internet (skenario dasar K=96)", f"2025: {(PR.v2025>=90).sum()} · 2030: {n90_2030} · 2045: {n90_2045} dari {len(PR)}", "ensemble per provinsi")
claim("F11", "Provinsi paling rendah pada 2045 (skenario dasar)", ", ".join(f"{p}{' ⚠' if r.n_titik < 4 else ''} {r.f2045:.0f}%" for p, r in low.iterrows()), "ensemble per provinsi; ⚠ = 2 titik data (pemekaran), memakai laju median 32 provinsi")
pp = PR[PR.n_titik < 4][["v2025", "f2045", "f2045_laju_sendiri"]].round(1)
display(pp)
claim("F15", "Provinsi Papua (2 titik karena pemekaran): proyeksi 2045 laju median vs laju sendiri", "; ".join(f"{p} {r.f2045:.0f}% vs {r.f2045_laju_sendiri:.0f}%" for p, r in pp.iterrows()), "pooling laju median 32 provinsi vs ekstrapolasi 2 titik")
claim("F12", "Ketimpangan antarprovinsi (koefisien variasi)", f"{cv25:.3f} (2025) → {cv45:.3f} (2045)", "CV proyeksi dasar")

claim("F16", "Catatan konvergensi 2045", f"CV antarprovinsi turun ke {cv45:.3f} sebagian karena semua provinsi diberi batas atas K yang sama; urutan 2030 (n≥90% = {n90_2030}) lebih informatif daripada angka 2045", "keterbatasan model")
fig, ax = plt.subplots(figsize=(9.5, 9.5))
Q = PR.sort_values("f2030")
ax.hlines(Q.index, Q.v2025, Q.f2045, color="#D5D0C4", lw=2)
ax.scatter(Q.v2025, Q.index, color=GREY, s=24, label="2025 (data BPS)", zorder=3)
ax.scatter(Q.f2030, Q.index, color=NAVY, s=34, label="2030 (proyeksi dasar)", zorder=4)
ax.scatter(Q.f2045, Q.index, color=TERRA, s=24, alpha=.7, label="2045 (proyeksi dasar, K=96)", zorder=3)
for p in Q.index[Q.n_titik < 4]: ax.annotate("⚠ 2 titik" + (" (pemekaran)" if p in BREAK else ""), (Q.loc[p, "f2030"], p), xytext=(8, 5), textcoords="offset points", fontsize=7, color=TERRA)
ax.axvline(90, color=GREY, ls=":", lw=1); ax.text(90.4, -1.2, "90%", fontsize=8, color=GREY)
ax.tick_params(axis="y", labelsize=8)
ax.set(xlabel="% penduduk 5+ mengakses internet", title="Per provinsi, diurutkan menurut proyeksi 2030")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.45, 1.06), ncol=3, fontsize=8.5)
plt.tight_layout(); plt.savefig(FIG/"fig12_forecast_provinsi_2045.png", bbox_inches="tight"); plt.show()
""")

md(r"""
## 5. Uji sensitivitas batas atas K
""")

code(r"""
sens = []
for K in [K_LO, 94, K_BASE, 98, K_HI]:
    row = {"K": K}
    for col in ["Nasional", "Perdesaan"]:
        row[f"{col} 2045"] = ens(yrs, nat[col].values, K)[-1]
    row["Lansia 2045"] = ens([2021, 2022, 2023, 2024, 2025], lan.values, K)[-1]
    sens.append(row)
S = pd.DataFrame(sens).set_index("K"); display(S.round(1))
claim("F13", "Sensitivitas: proyeksi lansia 2045 bila K = 92 vs 99", f"{S.loc[K_LO,'Lansia 2045']:.1f}% vs {S.loc[K_HI,'Lansia 2045']:.1f}%", "ensemble deterministik per K", "BPS Statistik Lansia 2021–2025")
""")

md(r"""
## 6. Uji asumsi dan evaluasi model lansia 60+
Bagian ini menjawab tiga pertanyaan:
1. **Apakah asumsi OLS terpenuhi?** Kedua kurva ditaksir dengan OLS pada skala transformasi, jadi asumsinya diperiksa pada residual di skala itu: linearitas, kenormalan, autokorelasi, dan homoskedastisitas.
2. **Seberapa jauh tebakannya meleset?** Model dilatih hanya dengan tahun-tahun awal, lalu menebak tahun berikutnya yang sudah ada jawabannya (MAE, RMSE, bias).
3. **Apakah model overfit?** Galat data latih dibandingkan dengan galat data uji.

Pembagian datanya mengikuti urutan waktu, bukan diacak: latih 2021–2023 menebak 2024 dan 2025, lalu latih 2021–2024 menebak 2025. Tidak ada data validasi terpisah karena titiknya hanya lima.

p-value Durbin–Watson dan Breusch–Pagan dihitung dengan simulasi (200.000 residual normal acak dengan desain yang sama), karena tabel dan pendekatan chi-kuadratnya tidak akurat untuk n = 5.
""")

code(r"""
R6 = np.random.default_rng(42)   # generator terpisah, supaya hasil bagian 1–5 tidak berubah
yl = lan.loc[[2021, 2022, 2023, 2024, 2025]].values.astype(float); t5 = np.arange(5.); n5 = 5
X5 = np.c_[np.ones(n5), t5]; M5 = np.eye(n5) - X5 @ np.linalg.inv(X5.T @ X5) @ X5.T
dw = lambda e: (np.diff(e, axis=-1)**2).sum(-1)/(e**2).sum(-1)
def bp(e):
    g = e**2; g = g - g.mean(-1, keepdims=True); tc = t5 - t5.mean()
    return n5*((g @ tc)**2/(tc @ tc))/(g**2).sum(-1)
E0 = R6.standard_normal((200000, n5)) @ M5; D0, B0 = dw(E0), bp(E0)
rows = []; RES = {}
for K in [K_LO, K_BASE, K_HI]:
    for mname in TR:
        z = TR[mname][0](yl, K); e = M5 @ z; r = stats.linregress(t5, z); d = dw(e)
        if K == K_BASE: RES[mname] = e/np.sqrt((e**2).sum()/(n5-2))
        q = sm.OLS(z, np.c_[X5, t5**2]).fit()
        rows.append({"K": K, "model": mname, "R²": r.rvalue**2, "p kemiringan": r.pvalue, "p linearitas (suku kuadrat)": q.pvalues[2],
                     "p Shapiro–Wilk": stats.shapiro(e).pvalue, "Durbin–Watson": d, "p Durbin–Watson": 2*min((D0 <= d).mean(), (D0 >= d).mean()),
                     "p Breusch–Pagan": (B0 >= bp(e)).mean()})
UJI = pd.DataFrame(rows).set_index(["K", "model"]); display(UJI.round(4))
UJI.round(5).to_csv(PROC/"forecast_uji_asumsi_lansia.csv")
daya = np.mean([stats.shapiro(R6.exponential(size=5)).pvalue < .05 for _ in range(4000)])
print(f"Daya uji Shapiro–Wilk pada n = 5 untuk data yang jelas tidak normal (eksponensial): {daya:.0%}")
u = UJI.loc[K_BASE]; f3 = lambda c, k=3: " / ".join(f"{v:.{k}f}" for v in u[c]).replace(".", ",")
claim("F17", "Uji asumsi model lansia, K=96 (logistik / Gompertz)", f"p kemiringan {f3('p kemiringan', 4)} · p linearitas {f3('p linearitas (suku kuadrat)')} · Shapiro–Wilk {f3('p Shapiro–Wilk')} · Durbin–Watson {f3('p Durbin–Watson')} · Breusch–Pagan {f3('p Breusch–Pagan')}; n=5, daya uji rendah (Shapiro {daya:.0%})", "OLS pada skala transformasi; p DW dan BP dari simulasi", "BPS Statistik Lansia 2021–2025")
""")

code(r"""
panel = wide("internet_pct"); panel = panel.drop(index=[i for i in panel.index if i == "Indonesia" or "Papua" in i])[[2021, 2022, 2023, 2024, 2025]].dropna()
def kurva(name, x, y, q):
    x, y, q = np.asarray(x, float), np.asarray(y, float), np.asarray(q, float)
    if name == "linier": b, a = np.polyfit(x, y, 1); return a + b*q
    if name == "drift": return y[-1] + (y[-1]-y[0])/(x[-1]-x[0])*(q - x[-1])
    if name == "naif (= tahun terakhir)": return np.full(len(q), y[-1])
    w = W if name == "kurva-S gabungan" else {"logistik": .5, "gompertz": .5}
    out = 0
    for mname in TR:
        b, a = np.polyfit(x, TR[mname][0](y, K_BASE), 1); out = out + w[mname]*TR[mname][1](a + b*q, K_BASE)
    return out
NAMA = ["kurva-S gabungan", "kurva-S bobot 50/50", "linier", "drift", "naif (= tahun terakhir)"]
rms = lambda e: np.sqrt(np.mean(np.square(e)))
rows = []; GALAT = {}
for lab, D in [("Nasional", yl[None, :]), ("32 provinsi", panel.values)]:
    for nm in NAMA:
        tr = np.concatenate([kurva(nm, np.arange(h), r[:h], np.arange(h)) - r[:h] for h in (3, 4) for r in D])
        te = np.array([kurva(nm, np.arange(h), r[:h], [q])[0] - r[q] for h, q in ((3, 3), (3, 4), (4, 4)) for r in D]); GALAT[lab, nm] = te
        rows.append({"data": lab, "model": nm, "jumlah tebakan": len(te), "RMSE latih": rms(tr), "RMSE uji": rms(te), "MAE uji": np.abs(te).mean(), "bias uji": te.mean()})
EV = pd.DataFrame(rows).set_index(["data", "model"]); display(EV.round(2)); EV.round(4).to_csv(PROC/"forecast_evaluasi_lansia.csv")

def rentang80(y, h, q, galat_data, n=4000):
    x = np.arange(h, dtype=float); X = np.c_[np.ones(h), x]; iv = np.linalg.inv(X.T @ X); v = np.array([1, q]); out = []
    for mname in TR:
        for K in np.linspace(K_LO, K_HI, 5):
            z = TR[mname][0](y[:h], K); b = iv @ X.T @ z; s2 = ((z - X @ b)**2).sum()/(h-2)
            out.append(TR[mname][1](v @ b + np.sqrt(s2*(v @ iv @ v + galat_data))*R6.standard_t(h-2, int(n*W[mname]/5)), K))
    return np.percentile(np.concatenate(out), [10, 90])
a25 = panel[2025].values; CAK = {}
for lab, g in [("hanya parameter (dipakai di bagian 3)", 0), ("parameter + galat data", 1)]:
    R_ = np.array([rentang80(r, 4, 4, g) for r in panel.values]); CAK[lab] = np.mean((a25 >= R_[:, 0]) & (a25 <= R_[:, 1]))
    print(f"Cakupan rentang 80%, {lab}: {CAK[lab]:.0%} dari {len(a25)} provinsi")
ks, li, nv = (EV.loc[("32 provinsi", m)] for m in ["kurva-S gabungan", "linier", "naif (= tahun terakhir)"])
km = lambda v: f"{v:.2f}".replace(".", ",")
claim("F18", "Akurasi tebakan 1–2 tahun akses lansia, 32 provinsi", f"kurva-S MAE {km(ks['MAE uji'])}, RMSE {km(ks['RMSE uji'])} poin; linier {km(li['MAE uji'])} / {km(li['RMSE uji'])}; naif {km(nv['MAE uji'])} / {km(nv['RMSE uji'])} ({int(ks['jumlah tebakan'])} tebakan per model)", "backtest urut waktu", "BPS Statistik Lansia 2021–2025")
nk, nl = EV.loc[("Nasional", "kurva-S gabungan")], EV.loc[("Nasional", "linier")]
claim("F19", "Pemeriksaan overfit dan cakupan rentang, lansia", f"RMSE latih/uji nasional: kurva-S {km(nk['RMSE latih'])}/{km(nk['RMSE uji'])}, linier {km(nl['RMSE latih'])}/{km(nl['RMSE uji'])}; rentang 80% memuat nilai 2025 di {CAK['hanya parameter (dipakai di bagian 3)']:.0%} provinsi", "latih vs uji; cakupan empiris", "BPS Statistik Lansia 2021–2025")

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
ax = axes[0]
for (mname, e), c, mk in zip(RES.items(), [NAVY, TERRA], ["o", "s"]): ax.plot([2021, 2022, 2023, 2024, 2025], e, mk+"-", color=c, label=mname, lw=1.5)
ax.axhline(0, color=GREY, lw=1); ax.set_xticks([2021, 2022, 2023, 2024, 2025]); ax.set(ylabel="Residual terstandar", title="Residual model lansia (K = 96)"); ax.legend(frameon=False)
ax = axes[1]; q = EV.loc["32 provinsi"].drop(index="kurva-S bobot 50/50").sort_values("MAE uji", ascending=False)
ax.barh(q.index, q["MAE uji"], color=[TEAL if i.startswith("kurva") else GREY for i in q.index])
for i, v in enumerate(q["MAE uji"]): ax.text(v+.1, i, km(v), va="center", fontsize=9)
ax.set(xlabel="MAE (poin persen)", title="Rata-rata meleset, 96 tebakan di 32 provinsi")
plt.tight_layout(); plt.savefig(FIG/"fig16_uji_model_lansia.png", bbox_inches="tight"); plt.show()
""")

md(r"""
**Cara membaca hasilnya**
- **Asumsi:** tidak ada uji yang menolak asumsi pada taraf 5%, untuk ketiga nilai K. Ini **bukan bukti** bahwa asumsinya terpenuhi. Dengan 5 titik, uji-uji ini jarang bisa mendeteksi pelanggaran, seperti terlihat dari daya Shapiro–Wilk di atas. Tulis "tidak ditemukan pelanggaran", jangan "asumsi terbukti".
- **Akurasi:** kurva-S lebih kecil galatnya daripada garis lurus dan jauh lebih kecil daripada tebakan "sama dengan tahun lalu". Pada tebakan satu tahun dengan latih 2021–2023, garis lurus sedikit lebih baik, jadi keunggulannya tidak mutlak.
- **Overfit:** galat uji lebih besar daripada galat latih, dan itu wajar untuk semua model. Kurva-S hanya punya dua parameter per kurva. R² tinggi pada 5 titik bukan ukuran akurasi ramalan, jadi pakailah MAE dan RMSE uji.
- **Bobot gabungan** berasal dari backtest penduduk 5+ (bagian 2) yang ikut memakai data 2025. Karena itu bobot 50/50 ditampilkan sebagai pembanding, dan hasilnya hampir sama.
- **Batas validasi:** yang teruji hanya tebakan 1–2 tahun ke depan. Angka 2030 dan 2045 tidak punya kunci jawaban, jadi selalu tulis dengan rentangnya.
""")

code(r"""
reg = EXP/"CLAIMS_REGISTER.md"; txt = reg.read_text(encoding="utf-8")
bagian = re.split(r"\n\n## Forecasting \(notebook 03\)", txt); txt = bagian[0]
m_ = re.search(r"\n\n## (?!Forecasting \(notebook 03\)).*", bagian[1], re.S) if len(bagian) > 1 else None
ekor = m_.group(0) if m_ else ""   # bagian notebook lain (mis. notebook 04) tetap dipertahankan
txt += "\n\n## Forecasting (notebook 03)\n\n| ID | Klaim | Nilai | Metode | Sumber |\n|---|---|---|---|---|\n" + "".join(
    f"| {c['id']} | {c['klaim']} | {c['nilai']} | {c['metode']} | {c['sumber']} |\n" for c in CLAIMS)
reg.write_text(txt.rstrip("\n") + (ekor or "\n"), encoding="utf-8")
json.dump(CLAIMS, open(EXP/"claims_03_forecast.json", "w"), ensure_ascii=False, indent=1)
print(len(CLAIMS), "klaim forecasting ditulis")
""")

md(r"""
## Cara membaca dan memakai di poster
- Tulis angka 2045 **bersama rentangnya**, misalnya "sekitar X% (rentang Y–Z%)". Jangan menulisnya sebagai angka tunggal.
- Pesan yang paling kuat adalah **urutannya**: perdesaan menyusul kota, lansia makin dekat dengan penduduk umum, dan provinsi Papua pemekaran tetap paling jauh. Pesan ini bertahan di semua skenario K.
- Model mengasumsikan pola 2022–2025 berlanjut tanpa guncangan, seperti perubahan kebijakan, krisis, atau perubahan definisi Susenas.
- Lansia dimodelkan dari datanya sendiri (2021–2025), dan hasilnya naik cepat (sekitar separuh lansia online pada 2029). Ini **konsisten dengan logika kohort**: lansia 2045 adalah orang yang sekarang berumur 40–60 tahun (Gen X dan Milenial awal), dan sebagian besar dari mereka sudah online. Namun lonjakan 2025 sangat mempengaruhi lajunya, jadi bacalah 2029 sebagai "akhir dekade ini", bukan tahun pasti.
- Backtest jangka pendek tidak bisa membedakan model (F01–F02). Pilihan kurva-S untuk 2045 didasarkan pada logika batas atas (F14), bukan karena kurva-S lebih akurat di 1–2 tahun.
""")

nb = nbf.v4.new_notebook(); nb["cells"] = C
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
path = os.path.join(ROOT, "notebooks", "03_forecasting_internet_2045.ipynb")
nbf.write(nb, path); print("tulis", path, len(C), "sel")
