"""Membangun notebooks/04_forecast_risiko_penipuan_lansia.ipynb."""
import nbformat as nbf, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = []
md = lambda s: C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: C.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Forecast Tingkat Ketertipuan Lansia 2024–2045 dan Peran Penipuan Berbasis AI

**Pertanyaan:** bagaimana tingkat lansia yang menjadi korban akan bergerak sampai 2045? Naik, turun, atau naik lalu turun? Seberapa besar peran penipuan berbasis AI?

## Target dan keterbatasannya
Tidak ada data resmi "% lansia yang tertipu" per tahun. Proksi terdekat yang konsisten adalah **% lansia yang pernah menjadi korban kejahatan dalam setahun terakhir** (BPS, Susenas Maret).
- **Definisi BPS:** pencurian, penganiayaan, pencurian dengan kekerasan, pelecehan seksual, dan **kejahatan lainnya**, termasuk percobaannya. Penipuan tidak punya kategori sendiri; kemungkinan masuk "kejahatan lainnya".
- **Deret:** 2018–2020 dibaca dari Gambar 6.10 *Statistik Lansia 2022*. 2021–2025 dari tabel tiap edisi (2021 Tabel 7.6; 2022 Tabel 6.7; 2023–2025 Tabel 6.8).
- **Edisi 2026 belum terbit**, jadi 2026 diperlakukan sebagai *nowcast* yang nanti bisa dicek.

## Faktor (prediktor)
| Faktor | Data | Sumber |
|---|---|---|
| **Paparan A:** % lansia 60+ yang mengakses internet | 2021–2025; 2018–2020 di-*backcast* dengan kurva logistik | BPS Statistik Lansia |
| **Paparan B:** % penduduk 5+ yang mengakses internet | 2022–2025; 2018–2021 di-backcast | **BPS Statistik Telekomunikasi 2025 (PDF yang diberikan)**, Lampiran 10 |
| **Ancaman AI:** indeks Google Trends "deepfake", "suara AI", "video AI" (rata-rata relatif terhadap 2025) | 2018–2026, tahunan | Google Trends |
| **Kerentanan:** literasi keuangan usia 51–79 | 2024–2026 | OJK SNLIK (dipakai di skenario) |
| *Konteks* | e-banking 15,11% pengguna internet (2025); laporan IASC 2024–2026 | Telekomunikasi 2025 Gambar 17; OJK (sekunder) |

## Split (sesuai permintaan)
**Latih 2018–2023 · validasi 2024 · uji 2025 · nowcast 2026.** Dengan hanya 8 titik tahunan, split ini adalah uji kewajaran, bukan pembuktian statistik yang kuat.
""")

code(r"""
import warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt, matplotlib as mpl, json, re
from scipy.optimize import curve_fit
from scipy import stats
ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
PROC, FIG, EXP, RAW = ROOT/"data"/"processed", ROOT/"figures", ROOT/"exports", ROOT/"data"/"raw"
NAVY, TERRA, TEAL, GREY, GOLD = "#0F1E36", "#C8553D", "#1B998B", "#9AA0A6", "#D9A21B"
mpl.rcParams.update({"figure.dpi": 110, "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
RNG = np.random.default_rng(60)
CLAIMS = []
def claim(cid, teks, nilai, metode, sumber):
    CLAIMS.append(dict(id=cid, klaim=teks, nilai=nilai, metode=metode, sumber=sumber)); print(f"[{cid}] {teks} → {nilai}")

YRS = np.arange(2018, 2026)
Y = pd.Series([1.31, 1.10, 0.97, 0.79, 0.48, 0.47, 0.47, 0.79], index=YRS, name="lansia_korban_pct")
SRC_Y = {2018: "Gambar 6.10 Lansia 2022", 2019: "Gambar 6.10 Lansia 2022", 2020: "Gambar 6.10 Lansia 2022", 2021: "Tabel 7.6 Lansia 2021",
         2022: "Tabel 6.7 Lansia 2022", 2023: "Tabel 6.8 Lansia 2023", 2024: "Tabel 6.8 Lansia 2024", 2025: "Tabel 6.8 Lansia 2025"}
# galat baku: 2025 dipublikasikan (RSE 5,24%); tahun lain diaproksimasi dengan RSE ∝ sqrt((1-p)/p), ukuran sampel dianggap setara
p25 = 0.0079; rse = lambda p: 5.24*np.sqrt((1-p)/p)/np.sqrt((1-p25)/p25)
SE = pd.Series([Y[t]*rse(Y[t]/100)/100 for t in YRS], index=YRS)
long = pd.read_csv(PROC/"bps_lansia_provinsi_long.csv")
lan = long[(long.indikator == "internet_pct") & (long.provinsi == "Indonesia")].set_index("tahun").nilai
pen = long[(long.indikator == "internet_penduduk_pct") & (long.provinsi == "Indonesia")].set_index("tahun").nilai
tr = pd.read_csv(RAW/"google_trends"/"trends_ai_terms_monthly_2018_2026.csv", parse_dates=["date"], index_col="date")
tr = tr[tr.index < "2026-12-01"]; ann = tr.groupby(tr.index.year).mean()
T = ((ann["deepfake"]/ann.loc[2025, "deepfake"]) + (ann["suara AI"]/ann.loc[2025, "suara AI"]) + (ann["video AI"]/ann.loc[2025, "video AI"]))/3
fc = pd.read_csv(PROC/"forecast_internet_2026_2045.csv", header=[0, 1], index_col=0)
display(pd.DataFrame({"target_%": Y, "SE≈": SE.round(3), "sumber": pd.Series(SRC_Y)}))
z = (Y[2025]-Y[2024])/np.sqrt(SE[2025]**2 + SE[2024]**2)
claim("R01", "Lansia korban kejahatan 2018→2024→2025", f"{Y[2018]:.2f}% → {Y[2024]:.2f}% → {Y[2025]:.2f}% (lonjakan +{Y[2025]-Y[2024]:.2f} poin, z≈{z:.1f})", "Susenas; uji beda dua proporsi (SE 2024 diaproksimasi)", "BPS Statistik Lansia 2021–2025, Gambar 6.10 edisi 2022")
""")

md(r"""
## 1. Menyiapkan faktor (backcast paparan 2018–2021)
""")

code(r"""
def logistic_fit(years, vals, K=96.0):
    z = np.log((vals/K)/(1-vals/K)); b, a = np.polyfit(years - 2020, z, 1)
    return lambda t: K/(1+np.exp(-(a + b*(np.asarray(t) - 2020))))
fA = logistic_fit(lan.index.values.astype(float), lan.values); fB = logistic_fit(pen.index.values.astype(float), pen.values)
EA = pd.Series({t: (lan[t] if t in lan.index else fA(t)) for t in range(2018, 2027)})
EB = pd.Series({t: (pen[t] if t in pen.index else fB(t)) for t in range(2018, 2027)})
EA[2026] = fc.loc[2026, ("Lansia 60+", "median")]; EB[2026] = fc.loc[2026, ("Nasional", "median")]
F = pd.DataFrame({"target": Y, "paparan_lansia": EA, "paparan_penduduk": EB, "ancaman_AI": T})
F["sumber_paparan_lansia"] = ["backcast" if t < 2021 else ("forecast" if t > 2025 else "BPS") for t in F.index]
F["sumber_paparan_penduduk"] = ["backcast" if t < 2022 else ("forecast" if t > 2025 else "BPS Telekom") for t in F.index]
display(F.round(3))
F.round(4).to_csv(PROC/"risiko_lansia_faktor_2018_2026.csv")
cor = F.loc[2021:2025, ["target", "paparan_lansia", "paparan_penduduk", "ancaman_AI"]].corr(method="spearman").target
claim("R02", "Korelasi Spearman target vs faktor (2021–2025, n=5; deskriptif)", f"paparan lansia {cor['paparan_lansia']:.2f}, paparan penduduk {cor['paparan_penduduk']:.2f}, ancaman AI {cor['ancaman_AI']:.2f}", "Spearman, n=5", "BPS + Google Trends")
""")

md(r"""
## 2. Model kandidat dan split latih/validasi/uji
- **M0 Naif:** tahun depan sama dengan tahun ini.
- **M1 Tren linear**
- **M2 Peluruhan eksponensial:** hanya kejahatan konvensional yang terus turun.
- **M3 Struktural A:** y = a·e^(−λ(t−2018)) + β·(paparan lansia/100)·ancaman AI
- **M3 Struktural B:** idem, tapi paparan memakai **penduduk 5+ dari PDF Telekomunikasi**
- **M4 Regresi faktor:** y = c₀ + c₁·paparan lansia + c₂·ancaman AI

Semua model diestimasi dengan *weighted least squares*, dengan bobot 1/SE². Ada dua skema:
- **(i)** latih 2018–2023, tebak 2024 (validasi) dan 2025 (uji).
- **(ii)** latih 2018–2024, tebak 2025 (uji), seperti *rolling origin*.
""")

code(r"""
def m_struct(Ecol):
    def f(X, a, lam, beta):
        t, E, Tt = X; return a*np.exp(-lam*(t-2018)) + beta*(E/100)*Tt
    return f
def fit_predict(name, tr_years, pr_years):
    t = np.array(tr_years); y = Y.loc[t].values; s = SE.loc[t].values; tp = np.array(pr_years)
    if name == "M0 naif": return np.full(len(tp), y[-1]), None
    if name == "M1 linear":
        w = 1/s**2; b, a = np.polyfit(t, y, 1, w=np.sqrt(w)); return a + b*tp, (a, b)
    if name == "M2 peluruhan":
        p, _ = curve_fit(lambda t, a, lam: a*np.exp(-lam*(t-2018)), t, y, p0=[1.3, .15], sigma=s, bounds=([0, 0], [5, 2])); return p[0]*np.exp(-p[1]*(tp-2018)), p
    if name.startswith("M3"):
        E = EA if "A" in name else EB; f = m_struct(E)
        X = (t, E.loc[t].values, T.loc[t].values); Xp = (tp, E.loc[tp].values, T.loc[tp].values)
        p, cov = curve_fit(f, X, y, p0=[1.3, .15, .5], sigma=s, bounds=([0, 0, 0], [5, 2, 20]), maxfev=20000); return f(Xp, *p), (p, cov)
    if name == "M4 regresi faktor":
        X = np.c_[np.ones(len(t)), EA.loc[t].values, T.loc[t].values]; w = 1/s
        c = np.linalg.lstsq(X*w[:, None], y*w, rcond=None)[0]; Xp = np.c_[np.ones(len(tp)), EA.loc[tp].values, T.loc[tp].values]; return Xp @ c, c
names = ["M0 naif", "M1 linear", "M2 peluruhan", "M3 struktural A (lansia)", "M3 struktural B (penduduk 5+)", "M4 regresi faktor"]
rows = []
for n in names:
    p1, _ = fit_predict(n, range(2018, 2024), [2024, 2025]); p2, _ = fit_predict(n, range(2018, 2025), [2025])
    rows.append({"model": n, "val 2024 (latih ≤2023)": p1[0], "uji 2025 (latih ≤2023)": p1[1], "uji 2025 (latih ≤2024)": p2[0]})
ev = pd.DataFrame(rows).set_index("model")
ev["galat val 2024"] = ev["val 2024 (latih ≤2023)"] - Y[2024]; ev["galat uji 2025 (≤2023)"] = ev["uji 2025 (latih ≤2023)"] - Y[2025]; ev["galat uji 2025 (≤2024)"] = ev["uji 2025 (latih ≤2024)"] - Y[2025]
display(ev.round(3))
ev.round(4).to_csv(PROC/"risiko_lansia_evaluasi_split.csv")
best_val = ev["galat val 2024"].abs().idxmin(); best_test = ev["galat uji 2025 (≤2024)"].abs().idxmin()
claim("R03", "Validasi 2024 (latih 2018–2023): model terbaik", f"{best_val} (galat {ev.loc[best_val,'galat val 2024']:+.3f} poin)", "split temporal", "BPS + Google Trends")
claim("R04", "Uji 2025: tidak ada model yang dilatih ≤2023 menangkap lonjakan", f"galat terkecil {ev['galat uji 2025 (≤2023)'].abs().min():.2f} poin dari aktual {Y[2025]:.2f} (model struktural B {ev.loc['M3 struktural B (penduduk 5+)','uji 2025 (latih ≤2023)']:.2f})", "split temporal", "BPS + Google Trends")
claim("R05", "Uji 2025 dengan latih ≤2024 (rolling origin)", f"terbaik {best_test} (tebakan {ev.loc[best_test,'uji 2025 (latih ≤2024)']:.2f} vs aktual {Y[2025]:.2f}); peluruhan murni menebak {ev.loc['M2 peluruhan','uji 2025 (latih ≤2024)']:.2f}", "rolling origin", "BPS + Google Trends")
""")

md(r"""
## 3. Model final, dekomposisi, dan nowcast 2026
Model struktural diestimasi dengan semua data 2018–2025. Ketidakpastian parameternya diambil dari *parametric bootstrap*: setiap tahun target diacak sesuai SE-nya, lalu model di-fit ulang 3.000 kali.
""")

code(r"""
def fit_all(Ecur, yv):
    f = m_struct(Ecur); X = (YRS, Ecur.loc[YRS].values, T.loc[YRS].values)
    p, _ = curve_fit(f, X, yv, p0=[1.3, .15, .5], sigma=SE.values, bounds=([0, 0, 0], [5, 2, 20]), maxfev=20000); return p
use = "A"; E = EA
P0 = fit_all(E, Y.values)
boot = []
for _ in range(3000):
    try: boot.append(fit_all(E, np.clip(RNG.normal(Y.values, SE.values), .05, None)))
    except Exception: pass
B = np.array(boot); print("parameter (a, λ, β):", P0.round(3), "| bootstrap n =", len(B))
conv = P0[0]*np.exp(-P0[1]*(YRS-2018)); dig = Y.values - conv
dec = pd.DataFrame({"aktual": Y.values, "konvensional (model)": conv, "sisa = komponen digital": dig, "porsi digital %": 100*dig/Y.values}, index=YRS)
display(dec.round(3))
claim("R06", "Dekomposisi 2025: komponen konvensional vs digital", f"konvensional ≈{conv[-1]:.2f}%, digital ≈{dig[-1]:.2f}% ({100*dig[-1]/Y[2025]:.0f}% dari total); 2022: digital ≈{max(dig[4],0):.2f}%", "model struktural (paparan × ancaman AI)", "BPS + Google Trends")
nc = np.array([b[0]*np.exp(-b[1]*8) + b[2]*(E[2026]/100)*T[2026] for b in B])
claim("R07", "Nowcast 2026 (uji nanti saat BPS Lansia 2026 terbit)", f"{np.median(nc):.2f}% (80%: {np.percentile(nc,10):.2f}–{np.percentile(nc,90):.2f})", "model struktural + Trends 2026 + proyeksi paparan 2026", "BPS + Google Trends")
""")

md(r"""
## 4. Skenario 2026–2045: apakah penipuan AI akan naik atau turun?
Proyeksi 2045 tidak bisa diambil dari 8 titik data saja. Yang bisa dilakukan adalah memproyeksikan setiap **komponen** dengan asumsi yang eksplisit:

| Komponen | Asumsi |
|---|---|
| Kejahatan konvensional | **Ditahan di level 2025** (≈0,23%). Penurunan 2018–2025 sebagian terjadi di era pandemi, jadi tidak diekstrapolasi terus ke nol |
| Paparan lansia | Proyeksi kurva-S notebook 03 (median: 60,7% pada 2030, 92,3% pada 2045) |
| Ancaman AI mentah | Kemampuan dan ketersediaan AI terus naik lalu jenuh di 2× level 2025 sekitar 2032 (logistik) |
| Kerentanan | Faktor literasi keuangan 51–79: (100 − literasi)/(100 − literasi 2026) |
| Perlindungan P | Pengali ancaman efektif, berbeda per skenario |

**Skenario**
- **S1 · Tanpa perlindungan baru:** P = 1, literasi stagnan di level 2026.
- **S2 · Perlindungan bertahap:** label konten AI, blokir IASC, dan literasi naik sesuai tren SNLIK (+3 poin/tahun, jenuh di 90). P turun 5% per tahun mulai 2027.
- **S3 · Intervensi kuat mulai 2027:** keluarga, platform, dan regulator bergerak bersama. P turun 15% per tahun sampai lantai 0,25, dan literasi naik 4,5 poin/tahun.
""")

code(r"""
H = np.arange(2026, 2046)
Tmax = 2.0; T26 = T[2026]
c0 = Tmax/T26 - 1; r = np.log(c0/(1/0.95 - 1))/6     # logistik: mulai T2026, mencapai 95% Tmax pada 2032
Traw = pd.Series(Tmax/(1 + c0*np.exp(-r*(H-2026))), index=H)
assert Traw.is_monotonic_increasing and abs(Traw[2032]/Tmax - .95) < .01
CONV_FLAT = True   # proyeksi: kejahatan konvensional ditahan di level 2025 (penurunan 2018–2025 sebagian era pandemi)
Elan = fc.xs("median", axis=1, level=1)["Lansia 60+"].loc[H]
Elan_draw = fc["Lansia 60+"].loc[H]
lit26 = 60.01
def literacy(rate, cap=90.0):
    return pd.Series([min(cap, lit26 + rate*(t-2026)) for t in H], index=H)
SCEN = {"S1 tanpa perlindungan baru": dict(P=pd.Series(1.0, index=H), L=literacy(0.0)),
        "S2 perlindungan bertahap": dict(P=pd.Series([0.95**max(0, t-2026) for t in H], index=H), L=literacy(3.0)),
        "S3 intervensi kuat": dict(P=pd.Series([max(0.25, 0.85**max(0, t-2026)) for t in H], index=H), L=literacy(4.5))}
OUT = {}
for name, sc in SCEN.items():
    susc = (100 - sc["L"])/(100 - lit26)
    sims = np.array([(b[0]*np.exp(-b[1]*7) if CONV_FLAT else b[0]*np.exp(-b[1]*(H-2018))) + b[2]*(Elan.values/100)*Traw.values*sc["P"].values*susc.values for b in B])
    q = np.percentile(sims, [10, 50, 90], axis=0)
    OUT[name] = pd.DataFrame(q.T, index=H, columns=["p10", "median", "p90"])
res = pd.concat(OUT, axis=1); res.round(3).to_csv(PROC/"risiko_lansia_skenario_2026_2045.csv")
sens = {}
for tm in [1.5, 2.0, 3.0]:
    c_ = tm/T26 - 1; r_ = np.log(c_/(1/0.95 - 1))/6; Tr = tm/(1 + c_*np.exp(-r_*(H-2026)))
    v = P0[0]*np.exp(-P0[1]*7) + P0[2]*(Elan.values/100)*Tr
    sens[tm] = dict(S1_2030=v[H == 2030][0], S1_2045=v[-1])
display(pd.DataFrame(sens).T.round(2))
claim("R09", "Sensitivitas S1 terhadap batas ancaman AI (Tmax = 1,5 / 2 / 3 × level 2025)", " · ".join(f"Tmax {k}: 2045 {v['S1_2045']:.2f}%" for k, v in sens.items()) + "; rentang bootstrap hanya memuat ketidakpastian parameter, asumsi skenario lebih menentukan", "skenario deterministik", "model struktural")
display(res.loc[[2026, 2028, 2030, 2035, 2040, 2045]].round(2))
for name, d in OUT.items():
    pk = d["median"].idxmax()
    claim(f"R08-{name.split()[0]}", f"Skenario {name}: % lansia korban (median [80%])",
          f"2030: {d.loc[2030,'median']:.2f} [{d.loc[2030,'p10']:.2f}–{d.loc[2030,'p90']:.2f}] · 2035: {d.loc[2035,'median']:.2f} · 2045: {d.loc[2045,'median']:.2f} [{d.loc[2045,'p10']:.2f}–{d.loc[2045,'p90']:.2f}] · puncak {pk} ({d.loc[pk,'median']:.2f})",
          "model struktural + skenario komponen, bootstrap 3.000×", "BPS + Google Trends + OJK SNLIK + proyeksi notebook 03")
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(13.5, 5), gridspec_kw={"width_ratios": [1.25, 1]})
ax = axes[0]
ax.errorbar(YRS, Y.values, yerr=1.96*SE.values, fmt="o-", color=NAVY, lw=2.2, capsize=3, label="Data BPS (±95%)")
ax.plot(YRS, conv, ":", color=GREY, lw=1.6, label="Komponen konvensional (model)")
cols = {"S1 tanpa perlindungan baru": TERRA, "S2 perlindungan bertahap": GOLD, "S3 intervensi kuat": TEAL}
for name, d in OUT.items():
    c = cols[name]; ax.fill_between(H, d.p10, d.p90, color=c, alpha=.14, lw=0); ax.plot(H, d["median"], "--", color=c, lw=2, label=name)
    ax.annotate(f"{d.loc[2045,'median']:.2f}%", (2045, d.loc[2045, "median"]), xytext=(5, 0), textcoords="offset points", color=c, fontsize=9, fontweight="bold", va="center")
ax.axvspan(2017.5, 2023.5, color=NAVY, alpha=.04); ax.text(2018, ax.get_ylim()[1]*.97 if ax.get_ylim()[1] > 0 else 1, "latih", fontsize=8, color=GREY)
ax.axvline(2024, color=GOLD, lw=.8); ax.text(2024.1, .05, "val", fontsize=8, color=GOLD)
ax.axvline(2025, color=TERRA, lw=.8); ax.text(2025.1, .05, "uji", fontsize=8, color=TERRA)
ax.axhline(0.5, color=GREY, lw=.8, ls="-."); ax.text(2018, .53, "target Stranas Kelanjutusiaan 0,50%", fontsize=8, color=GREY)
ax.set(xlim=(2017.5, 2047.8), ylim=(0, None), ylabel="% lansia korban kejahatan (setahun terakhir)", title="Lansia korban: data 2018–2025 dan tiga skenario sampai 2045")
ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0.07, 1.0))
ax = axes[1]
ax.bar(YRS, np.clip(conv, 0, None), color=GREY, label="konvensional (model)")
ax.bar(YRS, np.clip(dig, 0, None), bottom=np.clip(conv, 0, None), color=[TERRA if t >= 2023 else "#E8B9AC" for t in YRS], label="sisa = data − konvensional (bermakna mulai 2023)")
ax.set_ylim(0, 1.45)
ax2 = ax.twinx(); ax2.plot(T.index, T.values, "o-", color=NAVY, lw=1.6, label="indeks ancaman AI (2025 = 1)"); ax2.set_ylabel("indeks ancaman AI", color=NAVY)
ax2.spines["top"].set_visible(False)
ax.set(title="Kenapa 2025 melonjak: kejahatan konvensional turun, digital naik", ylabel="%"); ax.legend(frameon=False, fontsize=8, loc="upper center")
ax.set_xlabel("Sebelum 2023 ancaman AI ≈ 0, jadi sisa (warna muda) = galat model", fontsize=8.5, color=GREY)
plt.tight_layout(); plt.savefig(FIG/"fig15_risiko_penipuan_lansia_2045.png", bbox_inches="tight"); plt.show()
""")

code(r"""
reg = EXP/"CLAIMS_REGISTER.md"; txt = reg.read_text(encoding="utf-8")
txt = re.split(r"\n\n## Risiko penipuan lansia \(notebook 04\)", txt)[0]
txt += "\n\n## Risiko penipuan lansia (notebook 04)\n\n| ID | Klaim | Nilai | Metode | Sumber |\n|---|---|---|---|---|\n" + "".join(
    f"| {c['id']} | {c['klaim']} | {c['nilai']} | {c['metode']} | {c['sumber']} |\n" for c in CLAIMS)
reg.write_text(txt, encoding="utf-8"); json.dump(CLAIMS, open(EXP/"claims_04_risiko.json", "w"), ensure_ascii=False, indent=1)
print(len(CLAIMS), "klaim ditulis")
""")

md(r"""
## Cara membaca
- **Fakta (dari data):** % lansia korban kejahatan turun dari 1,31% (2018) ke 0,47% (2023–2024), lalu melonjak ke 0,79% (2025). Lonjakan ini jauh di atas galat survei.
- **Tafsiran model (bukan bukti sebab-akibat):** pola ini cocok dengan cerita "kejahatan konvensional terus turun, sementara risiko digital naik seiring lansia online dan AI makin mudah dipakai". Data tidak memisahkan penipuan dari kejahatan lain, jadi komponen digital adalah **sisa** yang dijelaskan model.
- **Rentang (pita) di grafik** hanya memuat ketidakpastian parameter. Asumsi skenario (Tmax, laju perlindungan, literasi) jauh lebih menentukan; lihat R09.
- **Skenario 2045:** arahnya ditentukan oleh kecepatan perlindungan, bukan oleh lansianya. Tanpa perlindungan baru, angkanya terus naik mengikuti paparan dan kemampuan AI. Dengan perlindungan bertahap atau kuat, angkanya naik dulu lalu turun.
- **Uji nanti:** nowcast 2026 (R07) bisa dicek ketika BPS menerbitkan Statistik Penduduk Lanjut Usia 2026.
""")

nb = nbf.v4.new_notebook(); nb["cells"] = C
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
path = os.path.join(ROOT, "notebooks", "04_forecast_risiko_penipuan_lansia.ipynb")
nbf.write(nb, path); print("tulis", path, len(C), "sel")
