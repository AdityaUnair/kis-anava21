"""Membangun notebooks/01_analisis_lansia_penipuan_ai.ipynb dari daftar sel di bawah.
Jalankan lalu eksekusi:
  .venv/bin/python -P scripts/build_notebook.py
  .venv/bin/jupyter nbconvert --to notebook --execute --inplace notebooks/01_analisis_lansia_penipuan_ai.ipynb
"""
import nbformat as nbf, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = []
md = lambda s: C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: C.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Analisis KIS ANAVA #21: Lansia, Transformasi Digital, dan Penipuan Berbasis AI

**Tema:** Indonesia in Data: Towards Inclusive and Sustainable National Development · **Subtema:** Digital Transformation
**Judul kerja:** *Mereka Tidak Tertinggal, Kita yang Terlambat Melindungi*

Notebook ini mengikuti kerangka tim (Research Questions, lalu Header 15%, Latar Belakang 20%, Pembahasan 25%, dan Solusi 40%). Setiap angka yang dipakai di poster dicatat di *claims register* (`exports/CLAIMS_REGISTER.md`) beserta metode dan file sumbernya.

## Research Questions
1. **Seberapa cepat lansia masuk dunia digital, dan apakah ketertinggalannya dari penduduk umum menyempit?** (tren 2021–2025, Mann–Kendall, Theil–Sen, konvergensi β/σ)
2. **Siapa di antara lansia yang paling terhubung, dan apakah pemahaman keuangannya ikut naik?** (disparitas Susenas 2025, kesenjangan literasi–inklusi SNLIK 2024–2026)
3. **Di provinsi mana lansia paling terpapar sekaligus paling rentan?** (Indeks Kerentanan Digital-Finansial Lansia, uji sensitivitas, Monte Carlo, K-Means, Moran's I)
4. **Seberapa nyata ancaman konten AI dan penipuan digital, dan apa yang tidak tercatat?** (Google Trends dengan Mann–Kendall Hamed–Rao dan uji Pettitt, data IASC/GASA, tren preferensi fitur anti-penipuan APJII dengan Cochran–Armitage)
5. **Solusi apa yang paling didukung data, dan untuk siapa?** (matriks bukti → solusi → aktor)

> **Batasan utama:** tidak ada data resmi yang menyilangkan *usia korban × modus deepfake*. Notebook ini sengaja tidak membuat klaim kausal semacam itu (*ecological fallacy*). Yang ditunjukkan adalah **paparan** (lansia makin online dan memegang rekening), **kerentanan** (literasi, pendidikan, tinggal sendiri, kemiskinan), dan **ancaman** (lonjakan konten AI dan penipuan) secara terpisah.
""")

code(r"""
import os, json, math, warnings
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
from scipy import stats
import pymannkendall as mk
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA
import geopandas as gpd
warnings.filterwarnings("ignore")

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
DATA, PROC, FIG, EXP = ROOT/"data", ROOT/"data"/"processed", ROOT/"figures", ROOT/"exports"
FIG.mkdir(exist_ok=True); EXP.mkdir(exist_ok=True)
RNG = np.random.default_rng(21)

NAVY, TERRA, TEAL, GREY = "#0F1E36", "#C8553D", "#1B998B", "#9AA0A6"
mpl.rcParams.update({"figure.dpi": 110, "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titleweight": "bold"})

CLAIMS = []
def claim(cid, teks, nilai, metode, sumber):
    CLAIMS.append(dict(id=cid, klaim=teks, nilai=nilai, metode=metode, sumber=sumber))
    print(f"[{cid}] {teks} → {nilai}")

def savefig(name):
    plt.tight_layout(); plt.savefig(FIG/f"{name}.png", bbox_inches="tight"); plt.show()

long = pd.read_csv(PROC/"bps_lansia_provinsi_long.csv")
snlik = pd.read_csv(PROC/"compiled_snlik_umur.csv")
apjii = pd.read_csv(PROC/"compiled_apjii_2026.csv")
kar = pd.read_csv(PROC/"compiled_bps_lansia_karakteristik_2025.csv")
rilis = pd.read_csv(PROC/"compiled_iasc_gasa_imdi.csv")
print(long.shape, snlik.shape, apjii.shape, kar.shape, rilis.shape)
long.head()
""")

md(r"""
---
# Bagian I–II · Latar Belakang
## RQ1. Seberapa cepat lansia masuk dunia digital?
Sumber: BPS *Statistik Penduduk Lanjut Usia* 2021–2025 (Susenas Maret) untuk lansia 60+, dan BPS *Statistik Telekomunikasi Indonesia 2025* Lampiran 10 untuk penduduk umur 5+.
""")

code(r"""
def series(ind, prov="Indonesia"):
    s = long[(long.indikator == ind) & (long.provinsi == prov)].set_index("tahun")["nilai"].sort_index()
    return s
lan = series("internet_pct"); pen = series("internet_penduduk_pct")
nat = pd.DataFrame({"lansia_60plus": lan, "penduduk_5plus": pen})
nat["rasio_lansia_thd_penduduk"] = nat.lansia_60plus / nat.penduduk_5plus
nat["selisih_pp"] = nat.penduduk_5plus - nat.lansia_60plus
display(nat.round(3))

cagr = (lan[2025] / lan[2021]) ** (1/4) - 1
mk_l = mk.original_test(lan.values); sen_l = stats.theilslopes(lan.values, lan.index.values)
claim("C01", "Lansia 60+ yang mengakses internet 2021→2025", f"{lan[2021]:.2f}% → {lan[2025]:.2f}% ({lan[2025]/lan[2021]:.2f}×)", "Susenas Maret", "BPS Statistik Lansia 2021–2025")
claim("C02", "Pertumbuhan majemuk tahunan (CAGR) akses internet lansia 2021–2025", f"{cagr*100:.1f}%/tahun", "CAGR", "BPS Statistik Lansia 2021–2025")
claim("C03", "Tren akses internet lansia (Mann–Kendall, n=5)", f"S={mk_l.s}, p={mk_l.p:.3f}; Sen slope {sen_l.slope:.2f} pp/tahun", "Mann–Kendall + Theil–Sen", "BPS Statistik Lansia 2021–2025")
claim("C04", "Lonjakan tahunan terbesar", f"+{lan.diff().max():.2f} pp ({lan.diff().idxmax()-1}→{lan.diff().idxmax()})", "selisih tahunan", "BPS Statistik Lansia")
claim("C05", "Rasio akses internet lansia terhadap penduduk 5+, 2022→2025", f"{nat.rasio_lansia_thd_penduduk[2022]:.2f} → {nat.rasio_lansia_thd_penduduk[2025]:.2f}", "rasio", "BPS Lansia + Statistik Telekomunikasi 2025")
claim("C06", "Selisih akses lansia vs penduduk 5+, 2022→2025", f"{nat.selisih_pp[2022]:.1f} → {nat.selisih_pp[2025]:.1f} poin", "selisih", "BPS Lansia + Statistik Telekomunikasi 2025")
""")

code(r"""
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(lan.index, lan.values, "-o", color=TERRA, lw=2.5, label="Lansia 60+")
ax.plot(pen.index, pen.values, "-o", color=NAVY, lw=2.5, label="Penduduk 5+")
for x, y in lan.items(): ax.annotate(f"{y:.1f}", (x, y), xytext=(0, 8), textcoords="offset points", ha="center", color=TERRA)
for x, y in pen.items(): ax.annotate(f"{y:.1f}", (x, y), xytext=(0, 8), textcoords="offset points", ha="center", color=NAVY)
ax.fill_between(pen.index, lan.loc[pen.index], pen.values, color=GREY, alpha=.15)
ax.set(ylim=(0, 90), ylabel="% mengakses internet (3 bulan terakhir)", xticks=range(2021, 2026),
       title="Lansia mengejar, tapi jaraknya masih ~43 poin")
ax.legend(frameon=False); savefig("fig01_tren_internet_lansia_vs_penduduk")
""")

md(r"""
### Panel provinsi: apakah provinsi yang tertinggal ikut mengejar?
Analisis panel memakai **32 provinsi dengan batas wilayah tetap 2021–2025**. Papua dan Papua Barat dikeluarkan karena pemekaran 2022, dan empat provinsi baru hanya punya data 2024–2025.
- Uji tren per provinsi: Mann–Kendall (n=5, sehingga p minimum ≈0,027 hanya jika kenaikan terjadi setiap tahun) dan Theil–Sen.
- **Konvergensi β:** regresi pertumbuhan tahunan log terhadap log tingkat awal 2021. Kemiringan negatif berarti provinsi tertinggal tumbuh lebih cepat.
- **Konvergensi σ:** koefisien variasi antarprovinsi 2021 vs 2025.
""")

code(r"""
pan = long[long.indikator == "internet_pct"].pivot(index="provinsi", columns="tahun", values="nilai")
pan = pan.drop(index=["Indonesia"]).dropna()  # hanya provinsi dengan 5 tahun lengkap
pan = pan.drop(index=[p for p in ["Papua", "Papua Barat"] if p in pan.index])
yrs = np.array(pan.columns)
res = []
for p, row in pan.iterrows():
    t = mk.original_test(row.values); s = stats.theilslopes(row.values, yrs)
    res.append(dict(provinsi=p, v2021=row[2021], v2025=row[2025], sen_pp_thn=s.slope, mk_S=t.s, mk_p=t.p))
trend = pd.DataFrame(res).sort_values("sen_pp_thn", ascending=False)
n_sig = (trend.mk_p < .05).sum()
claim("C07", "Provinsi (batas tetap) dengan tren naik signifikan (MK p<0,05)", f"{n_sig} dari {len(trend)}", "Mann–Kendall per provinsi", "BPS Statistik Lansia 2021–2025")
claim("C08", "Laju tercepat (Theil–Sen)", ", ".join(f"{r.provinsi} {r.sen_pp_thn:.1f} pp/thn" for r in trend.head(3).itertuples()), "Theil–Sen", "BPS Statistik Lansia 2021–2025")

g = np.log(pan[2025] / pan[2021]) / 4; x0 = np.log(pan[2021])
ols = sm.OLS(g, sm.add_constant(x0)).fit()
cv21, cv25 = pan[2021].std() / pan[2021].mean(), pan[2025].std() / pan[2025].mean()
claim("C09", "Konvergensi β akses internet lansia antarprovinsi", f"β={ols.params.iloc[1]:.3f} (p={ols.pvalues.iloc[1]:.4f}), R²={ols.rsquared:.2f}", "OLS pertumbuhan log ~ log awal", "BPS Statistik Lansia 2021–2025")
claim("C10", "Konvergensi σ (koefisien variasi antarprovinsi)", f"{cv21:.2f} (2021) → {cv25:.2f} (2025)", "CV", "BPS Statistik Lansia 2021–2025")
trend.round(2).head(10)
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(12, 6.2), gridspec_kw={"width_ratios": [1.25, 1]})
t2 = trend.sort_values("v2025")
ax = axes[0]
ax.hlines(t2.provinsi, t2.v2021, t2.v2025, color=GREY, lw=2)
ax.scatter(t2.v2021, t2.provinsi, color=GREY, s=22, label="2021", zorder=3)
ax.scatter(t2.v2025, t2.provinsi, color=TERRA, s=26, label="2025", zorder=3)
ax.set(xlabel="% lansia mengakses internet", title="Semua provinsi naik 2021→2025"); ax.legend(frameon=False, loc="lower right")
ax.tick_params(axis="y", labelsize=8)
ax = axes[1]
ax.scatter(np.exp(x0), g*100, color=NAVY)
xs = np.linspace(x0.min(), x0.max(), 50)
ax.plot(np.exp(xs), (ols.params.iloc[0] + ols.params.iloc[1]*xs)*100, color=TERRA)
for p in ["DKI Jakarta", "Aceh", "Gorontalo", "Sulawesi Barat", "Nusa Tenggara Timur", "Kepulauan Riau"]:
    if p in pan.index: ax.annotate(p, (pan.loc[p, 2021], g[p]*100), fontsize=8, xytext=(4, 2), textcoords="offset points")
ax.set_xscale("log"); ax.set_xticks([5, 10, 20, 40]); ax.get_xaxis().set_major_formatter(mpl.ticker.ScalarFormatter()); ax.minorticks_off()
ax.set(xlabel="Akses internet lansia 2021 (%, skala log)", ylabel="Pertumbuhan rata-rata log per tahun (%)",
       title=f"Konvergensi β: yang tertinggal tumbuh lebih cepat (β={ols.params.iloc[1]:.2f})")
savefig("fig02_panel_provinsi_konvergensi")
""")

md(r"""
## RQ2a. Siapa di antara lansia yang paling terhubung, dan seberapa terpapar ke uang?
Susenas 2025 (Tabel 3.4, 6.3): HP, internet, dan rekening tabungan menurut karakteristik.
Catatan penting: penipuan **kloning suara** cukup lewat panggilan telepon atau WhatsApp. Karena itu, pengguna HP (bukan hanya pengguna internet) termasuk populasi yang terpapar.
""")

code(r"""
k = kar.pivot(index="karakteristik", columns="indikator", values="nilai")
order = ["Total", "Lansia Muda (60–69 tahun)", "Lansia Madya (70–79 tahun)", "Lansia Tua (80+ tahun)", "Laki-Laki", "Perempuan",
         "Nondisabilitas", "Disabilitas", "20% Teratas", "40% Menengah", "40% Terbawah"]
k = k.loc[[o for o in order if o in k.index], ["hp_pakai_pct", "internet_pct", "rekening_pct", "korban_kejahatan_pct"]]
display(k)
claim("C11", "Lansia pengguna HP vs pengguna internet (2025)", f"{k.loc['Total','hp_pakai_pct']:.2f}% vs {k.loc['Total','internet_pct']:.2f}% → {k.loc['Total','hp_pakai_pct']-k.loc['Total','internet_pct']:.1f} pp memakai HP tanpa internet", "selisih", "BPS Statistik Lansia 2025 Tabel 3.4")
claim("C12", "Rasio akses internet lansia 20% teratas vs 40% terbawah", f"{k.loc['20% Teratas','internet_pct']:.2f}% vs {k.loc['40% Terbawah','internet_pct']:.2f}% ({k.loc['20% Teratas','internet_pct']/k.loc['40% Terbawah','internet_pct']:.1f}×)", "rasio", "BPS Statistik Lansia 2025 Tabel 3.4")
claim("C13", "Akses internet lansia muda 60–69 vs lansia tua 80+", f"{k.loc['Lansia Muda (60–69 tahun)','internet_pct']:.2f}% vs {k.loc['Lansia Tua (80+ tahun)','internet_pct']:.2f}%", "perbandingan", "BPS Statistik Lansia 2025 Tabel 3.4")
claim("C14", "Lansia yang memiliki rekening tabungan (2025)", f"{k.loc['Total','rekening_pct']:.2f}%", "Susenas", "BPS Statistik Lansia 2025 Tabel 6.3")

fig, ax = plt.subplots(figsize=(8, 5))
kk = k.drop(index="Total").iloc[::-1]
y = np.arange(len(kk)); h = .27
for i, (c, col, lab) in enumerate([("hp_pakai_pct", NAVY, "Memakai HP"), ("internet_pct", TERRA, "Mengakses internet"), ("rekening_pct", TEAL, "Punya rekening")]):
    ax.barh(y + (i-1)*h, kk[c], height=h, color=col, label=lab)
ax.set_yticks(y, kk.index); ax.set_xlabel("% lansia"); ax.legend(frameon=False, loc="lower right")
ax.set_title("Paparan lansia 2025: HP > internet > rekening, timpang menurut umur dan pengeluaran")
savefig("fig03_disparitas_lansia_2025")
""")

md(r"""
## RQ2b. Apakah pemahaman keuangan ikut naik?
SNLIK (OJK–BPS) per kelompok umur. **Metode berbeda antartahun, jadi yang dibandingkan hanya pasangan yang setara:** *keberlanjutan* 2024→2025 dan *cakupan DNKI/komprehensif* 2025→2026. SNLIK 2026 memakai sampel 75.000 orang, sementara 2024–2025 memakai 10.800. Siaran pers tidak memuat galat baku, sehingga perbandingan ini deskriptif.
""")

code(r"""
s = snlik.copy(); s["gap_inklusi_literasi"] = s.inklusi_pct - s.literasi_pct
display(s.pivot_table(index=["tahun", "metode"], columns="kelompok_umur", values="gap_inklusi_literasi").round(2))
def get(t, m, g, c): return s[(s.tahun==t)&(s.metode==m)&(s.kelompok_umur==g)][c].iloc[0]
L26, I26, N26 = get(2026,"komprehensif(dnki)","51-79","literasi_pct"), get(2026,"komprehensif(dnki)","51-79","inklusi_pct"), get(2026,"komprehensif(dnki)","nasional","literasi_pct")
gap26 = s[(s.tahun==2026)&(s.kelompok_umur!="nasional")].set_index("kelompok_umur").gap_inklusi_literasi
claim("C15", "Usia 51–79: inklusi vs literasi keuangan (2026)", f"{I26:.2f}% vs {L26:.2f}% → selisih {I26-L26:.2f} poin", "selisih", "SNLIK 2026 (SPB 152)")
claim("C16", "Selisih inklusi–literasi 51–79 dibanding 26–35 (2026)", f"{gap26['51-79']:.2f} vs {gap26['26-35']:.2f} poin ({gap26['51-79']/gap26['26-35']:.2f}×)", "rasio selisih", "SNLIK 2026")
claim("C17", "Literasi 51–79 relatif terhadap nasional (2026)", f"{L26/N26:.3f}× (selisih {N26-L26:.2f} poin)", "rasio", "SNLIK 2026")
dl_k = get(2025,"keberlanjutan","51-79","literasi_pct") - get(2024,"keberlanjutan","51-79","literasi_pct")
di_k = get(2025,"keberlanjutan","51-79","inklusi_pct") - get(2024,"keberlanjutan","51-79","inklusi_pct")
dl_d = L26 - get(2025,"cakupan_dnki","51-79","literasi_pct"); di_d = I26 - get(2025,"cakupan_dnki","51-79","inklusi_pct")
claim("C18", "Perubahan 51–79, metode keberlanjutan 2024→2025", f"literasi +{dl_k:.2f} pp, inklusi +{di_k:.2f} pp (akses naik lebih cepat dari pemahaman)", "selisih metode setara", "SNLIK 2024, 2025")
claim("C19", "Perubahan 51–79, metode DNKI 2025→2026", f"literasi +{dl_d:.2f} pp, inklusi +{di_d:.2f} pp (selisih mulai menyempit)", "selisih metode setara", "SNLIK 2025, 2026")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axes[0]; d = s[(s.tahun==2026)&(s.kelompok_umur!="nasional")]
for i, r in enumerate(d.itertuples()):
    c = TERRA if r.kelompok_umur=="51-79" else GREY
    ax.plot([r.literasi_pct, r.inklusi_pct], [i, i], color=c, lw=3, alpha=.6)
    ax.scatter([r.literasi_pct], [i], color=TERRA, zorder=3); ax.scatter([r.inklusi_pct], [i], color=TEAL, zorder=3)
    ax.text(101, i, f"{r.gap_inklusi_literasi:.1f}", va="center", fontweight="bold" if r.kelompok_umur=="51-79" else None)
ax.set_yticks(range(len(d)), d.kelompok_umur); ax.set_xlim(50, 106)
ax.set(title="2026: akses jauh di depan pemahaman", xlabel="% (merah: literasi, teal: inklusi; angka: selisih)")
ax = axes[1]
for (m, yrs_), col in [(("keberlanjutan", [2024, 2025]), NAVY), (("komprehensif", [2025, 2026]), TERRA)]:
    sub = s[(s.kelompok_umur=="51-79") & (s.metode.str.contains(m if m!="komprehensif" else "dnki"))]
    sub = sub[sub.tahun.isin(yrs_)].sort_values("tahun")
    ax.plot(sub.tahun, sub.gap_inklusi_literasi, "-o", color=col, label=f"metode {m}")
    for r in sub.itertuples(): ax.annotate(f"{r.gap_inklusi_literasi:.1f}", (r.tahun, r.gap_inklusi_literasi), xytext=(0, 7), textcoords="offset points", ha="center")
ax.set(xticks=[2024, 2025, 2026], ylabel="selisih inklusi − literasi (poin)", title="Usia 51–79: selisih menurut metode yang setara")
ax.legend(frameon=False); savefig("fig04_snlik_literasi_inklusi")
""")

md(r"""
---
# Bagian III · Pembahasan
## RQ3. Di provinsi mana lansia paling terpapar **dan** paling rentan?
**Indeks Kerentanan Digital-Finansial Lansia (IKDL) 2025**, untuk 38 provinsi (Susenas Maret 2025):

| Dimensi | Indikator | Arah |
|---|---|---|
| Paparan (E) | % lansia mengakses internet · % lansia memakai HP · % lansia punya rekening | ↑ = lebih terpapar |
| Kerentanan (S) | Rata-rata lama sekolah lansia (dibalik) · % lansia tinggal sendiri · % lansia di 40% pengeluaran terbawah | ↑ = lebih rentan |

IKDL = √(E × S), dengan E dan S rata-rata indikator yang dinormalisasi min–maks. Rata-rata geometrik dipakai supaya provinsi baru dinilai tinggi jika **terpapar sekaligus rentan**.
Uji ketahanan:
1. Bobot alternatif: rata-rata aritmetik, bobot PCA, bobot entropi.
2. Monte Carlo 5.000 kali atas galat sampling akses internet (RSE Tabel 3.13).

Data korban kejahatan (Tabel 6.18) **tidak** dipakai karena RSE banyak provinsi >25% dan definisinya kejahatan umum, bukan khusus penipuan digital.
""")

code(r"""
w25 = long[long.tahun == 2025].pivot(index="provinsi", columns="indikator", values="nilai")
prov = w25.drop(index="Indonesia").copy()
E_cols, S_cols = ["internet_pct", "hp_pakai_pct", "rekening_pct"], ["rls_lansia_thn", "tinggal_sendiri_pct", "pengeluaran_40bawah_pct"]
print("NA per kolom:", prov[E_cols + S_cols].isna().sum().to_dict())
Z = prov[E_cols + S_cols].copy(); Z["rls_lansia_thn"] = -Z["rls_lansia_thn"]   # dibalik: pendidikan rendah = rentan
mm = pd.DataFrame(MinMaxScaler().fit_transform(Z), index=Z.index, columns=Z.columns)
def ikdl(m):
    E = m[E_cols].mean(axis=1); S = m[S_cols].mean(axis=1); return np.sqrt(E*S), E, S
prov["IKDL"], prov["E"], prov["S"] = ikdl(mm)
prov["rank"] = prov.IKDL.rank(ascending=False).astype(int)

# sensitivitas bobot
alt = {}
alt["aritmetik"] = mm.mean(axis=1)
pca = PCA(1).fit(StandardScaler().fit_transform(Z)); wp = np.abs(pca.components_[0]); alt["PCA"] = (mm * (wp/wp.sum())).sum(axis=1)
P = (mm + 1e-9) / (mm + 1e-9).sum(); ent = -(P*np.log(P)).sum()/np.log(len(P)); we = (1-ent)/(1-ent).sum(); alt["entropi"] = (mm*we).sum(axis=1)
top10 = set(prov.IKDL.nlargest(10).index)
sens = pd.DataFrame({k: dict(spearman=stats.spearmanr(prov.IKDL, v)[0], overlap_top10=len(top10 & set(v.nlargest(10).index))) for k, v in alt.items()}).T
display(sens.round(3))
print("Varians dijelaskan PC1:", pca.explained_variance_ratio_.round(3))

# Monte Carlo atas galat sampling internet
se = (prov.internet_rse/100*prov.internet_pct).fillna(0)
ranks = []
for _ in range(5000):
    Zs = Z.copy(); Zs["internet_pct"] = np.clip(RNG.normal(prov.internet_pct, se), 0, 100)
    ms = pd.DataFrame(MinMaxScaler().fit_transform(Zs), index=Zs.index, columns=Zs.columns)
    ranks.append(ikdl(ms)[0].rank(ascending=False))
R = pd.concat(ranks, axis=1)
prov["rank_p05"], prov["rank_p95"] = R.quantile(.05, axis=1), R.quantile(.95, axis=1)
prov["p_top10"] = (R <= 10).mean(axis=1)
top = prov.sort_values("IKDL", ascending=False)[["IKDL", "E", "S", "rank", "rank_p05", "rank_p95", "p_top10"] + E_cols + S_cols]
display(top.head(12).round(3))
claim("C20", "10 provinsi IKDL tertinggi (paparan × kerentanan lansia)", ", ".join(top.index[:10]), "indeks komposit geometrik", "BPS Statistik Lansia 2025")
claim("C21", "Ketahanan peringkat terhadap bobot alternatif", f"Spearman {sens.spearman.min():.2f}–{sens.spearman.max():.2f}; irisan top-10 {int(sens.overlap_top10.min())}–{int(sens.overlap_top10.max())}/10", "aritmetik, PCA, entropi", "BPS Statistik Lansia 2025")
claim("C22", "Provinsi yang ≥90% simulasi tetap di top-10", ", ".join(prov.index[prov.p_top10 >= .9]), "Monte Carlo 5.000× (RSE internet)", "BPS Statistik Lansia 2025 Tabel 3.13")
""")

md(r"""
### Tipologi provinsi (K-Means) dan pola spasial (Moran's I)
- K-Means pada 6 indikator terstandardisasi; k dipilih dari *silhouette* tertinggi pada k=2..6.
- Moran's I global untuk IKDL dengan bobot **k-tetangga terdekat (k=4)** antar-centroid. Bobot ini dipilih karena Indonesia kepulauan, sehingga banyak provinsi tidak bersentuhan darat. Signifikansi diuji dengan 9.999 permutasi. Ditambah LISA (Moran lokal) untuk mencari *hot spot*.
""")

code(r"""
X = StandardScaler().fit_transform(Z)
sil = {k_: silhouette_score(X, KMeans(k_, n_init=50, random_state=21).fit_predict(X)) for k_ in range(2, 7)}
smax = max(sil.values()); kbest = min(k_ for k_, v_ in sil.items() if v_ >= smax - 0.01)  # parsimoni: k terkecil dalam 0,01 dari maksimum
km = KMeans(kbest, n_init=50, random_state=21).fit(X)
prov["klaster"] = km.labels_
print("silhouette:", {k_: round(v, 3) for k_, v in sil.items()}, "→ k =", kbest, "(aturan parsimoni)")
prof = prov.groupby("klaster")[E_cols + S_cols + ["IKDL"]].mean().round(2)
prof["n"] = prov.groupby("klaster").size(); prof["anggota"] = prov.groupby("klaster").apply(lambda d: ", ".join(d.sort_values("IKDL", ascending=False).index[:6]))
display(prof)
claim("C23", "Tipologi provinsi (K-Means)", f"k={kbest} (silhouette {sil[kbest]:.3f}; semua k 2–6 di {min(sil.values()):.2f}–{smax:.2f} → struktur klaster lemah, tipologi hanya deskriptif)", "K-Means + silhouette + aturan parsimoni", "BPS Statistik Lansia 2025")

geo = gpd.read_file(DATA/"raw"/"geo"/"provinsi_38.geojson")
geo["provinsi"] = geo.PROVINSI.replace({"Daerah Istimewa Yogyakarta": "DI Yogyakarta", "Kepulauan Bangka Belitung": "Kep. Bangka Belitung"})
gm = geo.merge(prov[["IKDL", "klaster", "rank"] + E_cols + S_cols], left_on="provinsi", right_index=True, how="left")
print("provinsi tak cocok:", gm[gm.IKDL.isna()].provinsi.tolist())
cent = gm.to_crs(3395).geometry.centroid; xy = np.c_[cent.x, cent.y]
D = np.sqrt(((xy[:, None, :] - xy[None, :, :])**2).sum(-1)); np.fill_diagonal(D, np.inf)
W = np.zeros_like(D); nn = np.argsort(D, axis=1)[:, :4]
for i, js in enumerate(nn): W[i, js] = 1
W = W / W.sum(1, keepdims=True)
def moran(v, W):
    z = v - v.mean(); return len(v)/W.sum() * (z @ W @ z) / (z @ z)
v = gm.IKDL.values; I = moran(v, W)
perm = np.array([moran(RNG.permutation(v), W) for _ in range(9999)])
p_I = (np.sum(perm >= I) + 1) / (len(perm) + 1)
claim("C24", "Autokorelasi spasial IKDL (Moran's I, KNN k=4)", f"I={I:.3f}, E[I]={-1/(len(v)-1):.3f}, p(perm)={p_I:.4f}", "Moran's I + 9.999 permutasi", "BPS 2025 + GeoJSON 38 provinsi")
z = (v - v.mean())/v.std(); lag = W @ z
loc_p = []
for i in range(len(v)):
    others = np.delete(z, i); sims = np.array([W[i, np.arange(len(v)) != i] @ RNG.permutation(others) for _ in range(2999)])
    obs = z[i]*lag[i]; loc_p.append((np.sum(np.abs(z[i]*sims) >= abs(obs)) + 1)/3000)
gm["lisa"] = np.where(np.array(loc_p) < .05, np.where((z > 0) & (lag > 0), "High-High", np.where((z < 0) & (lag < 0), "Low-Low", "Outlier")), "tidak signifikan")
claim("C25", "Hot spot lokal (LISA High-High, p<0,05)", ", ".join(gm.loc[gm.lisa=="High-High", "provinsi"]) or "tidak ada", "Local Moran 2.999 permutasi", "BPS 2025 + GeoJSON")
""")

code(r"""
fig, axes = plt.subplots(2, 1, figsize=(11, 9.5))
gm.plot(column="IKDL", cmap="OrRd", linewidth=.3, edgecolor="white", ax=axes[0], legend=True,
        legend_kwds={"label": "IKDL (0–1)", "shrink": .6})
for r in gm.sort_values("IKDL", ascending=False).head(5).itertuples():
    c = r.geometry.representative_point(); axes[0].annotate(f"{int(r.rank)}. {r.provinsi}", (c.x, c.y), fontsize=8, ha="center")
axes[0].set_title("Indeks Kerentanan Digital-Finansial Lansia 2025: paparan × kerentanan"); axes[0].axis("off")
cmap = mpl.colors.ListedColormap([TEAL, NAVY, TERRA, "#E9C46A", "#8E7DBE", GREY][:kbest])
gm.plot(column="klaster", categorical=True, cmap=cmap, linewidth=.3, edgecolor="white", ax=axes[1], legend=True,
        legend_kwds={"title": "Klaster K-Means", "loc": "lower left", "fontsize": 8})
axes[1].set_title(f"Tipologi provinsi (k={kbest})"); axes[1].axis("off")
savefig("fig05_peta_ikdl_klaster")

fig, ax = plt.subplots(figsize=(7, 5.5))
ax.scatter(prov.E, prov.S, s=prov.IKDL*300, c=prov.klaster, cmap=cmap, alpha=.85, edgecolor="white")
ax.axvline(prov.E.median(), color=GREY, ls="--", lw=1); ax.axhline(prov.S.median(), color=GREY, ls="--", lw=1)
for p in prov.sort_values("IKDL", ascending=False).index[:8].tolist() + ["DKI Jakarta", "Papua Pegunungan"]:
    ax.annotate(p, (prov.loc[p, "E"], prov.loc[p, "S"]), fontsize=8, xytext=(4, 3), textcoords="offset points")
ax.set(xlabel="Paparan E (internet, HP, rekening)", ylabel="Kerentanan S (pendidikan rendah, tinggal sendiri, miskin)",
       title="Kuadran kanan atas = prioritas: terpapar sekaligus rentan"); savefig("fig06_kuadran_paparan_kerentanan")
""")

md(r"""
**Cara membaca hasil spasial.** Bila Moran's I tidak signifikan (lihat C24) dan tidak ada *hot spot* LISA, risiko lansia **tidak mengelompok per pulau/regional**. Provinsi berisiko tinggi tersebar (mis. DIY, Kepulauan Riau, Kalimantan, Sulawesi Tenggara, NTB). Implikasinya: penargetan perlu berbasis provinsi (dan lebih baik lagi kabupaten), bukan program "per pulau". Struktur klaster K-Means juga lemah (silhouette ≈0,25), jadi tipologi dipakai sebagai alat bantu deskripsi, bukan kategori tegas.
""")

md(r"""
---
## RQ4. Seberapa nyata ancaman AI dan penipuan digital?
### 4a. Google Trends (Indonesia, bulanan 2021–2026)
Indeks relatif 0–100 dalam satu permintaan, sehingga yang dibandingkan adalah **arah tren**, bukan volume absolut. Metode:
- Mann–Kendall dengan koreksi autokorelasi **Hamed–Rao** dan Sen's slope.
- **Uji Pettitt** untuk titik perubahan (*changepoint*).
""")

code(r"""
def pettitt(x):
    x = np.asarray(x, float); n = len(x)
    U = np.array([np.sum(np.sign(x[t+1:, None] - x[None, :t+1])) for t in range(n-1)])
    K = np.max(np.abs(U)); t = int(np.argmax(np.abs(U))); p = 2*np.exp(-6*K**2/(n**3 + n**2)); return t, K, min(p, 1)
tr = pd.concat([pd.read_csv(DATA/"raw"/"google_trends"/f, parse_dates=["date"], index_col="date").drop(columns="isPartial")
                for f in ["trends_ai_scam_terms_monthly.csv", "trends_modus_terms_monthly.csv"]], axis=1)
tr = tr[tr.index < "2026-12-01"]   # buang bulan parsial
rows = []
for c in tr.columns:
    h = mk.hamed_rao_modification_test(tr[c].values); t, K, pp = pettitt(tr[c].values)
    pre, post = tr[c].iloc[:t+1].mean(), tr[c].iloc[t+1:].mean()
    rows.append(dict(kata_kunci=c, tren=h.trend, p_HR=h.p, sen_per_tahun=h.slope*12, changepoint=tr.index[t].strftime("%Y-%m"),
                     p_pettitt=pp, rerata_sebelum=pre, rerata_sesudah=post))
trt = pd.DataFrame(rows).set_index("kata_kunci"); display(trt.round(4))
for c in ["video AI", "suara AI", "deepfake", "video palsu"]:
    r = trt.loc[c]
    claim(f"C26-{c}", f"Google Trends '{c}': tren & titik perubahan", f"{r.tren}, p={r.p_HR:.2g}; changepoint {r.changepoint} (rerata {r.rerata_sebelum:.1f}→{r.rerata_sesudah:.1f})", "MK Hamed–Rao + Pettitt", "Google Trends ID 2021-01–2026-11")
""")

code(r"""
fig, axes = plt.subplots(2, 4, figsize=(13, 5.5), sharex=True)
for ax, c in zip(axes.flat, tr.columns):
    ax.plot(tr.index, tr[c], color=TERRA if c in ["video AI", "suara AI", "deepfake", "video palsu"] else NAVY, lw=1.6)
    cp = pd.Timestamp(trt.loc[c, "changepoint"]); ax.axvline(cp, color=GREY, ls="--", lw=1)
    ax.set_title(f"{c}\n{trt.loc[c,'tren']}, cp {trt.loc[c,'changepoint']}", fontsize=9); ax.tick_params(labelsize=8)
fig.suptitle("Google Trends Indonesia 2021–2026: minat pada media sintetis melonjak (garis putus: changepoint Pettitt)", fontweight="bold")
savefig("fig07_google_trends")
""")

md(r"""
### 4b. Yang tercatat vs yang tidak tercatat (IASC, GASA, APJII)
Data IASC dan GASA berasal dari **pemberitaan media** atas rilis resmi (status `sekunder-media`), jadi perlu dicek ke rilis aslinya sebelum dipakai di poster. Data APJII dibaca langsung dari PDF yang diunduh.
""")

code(r"""
r = rilis.copy(); r["tanggal_cutoff"] = pd.to_datetime(r.tanggal_cutoff)
lap = r[(r.lembaga=="IASC") & (r.indikator=="laporan_kumulatif")].sort_values("tanggal_cutoff").set_index("tanggal_cutoff").nilai
rate_all = (lap.iloc[-1] - lap.iloc[0]) / (lap.index[-1] - lap.index[0]).days
rate_last = (lap.iloc[-1] - lap.iloc[-2]) / (lap.index[-1] - lap.index[-2]).days
# interpolasi linear jumlah laporan per 30 Jun 2026 untuk menghitung porsi AI
t_ai = pd.Timestamp("2026-06-30"); x_ = (lap.index - lap.index[0]).days
lap_jun = np.interp((t_ai - lap.index[0]).days, x_, lap.values)
val = lambda ind: r[r.indikator==ind].sort_values("tanggal_cutoff").nilai.iloc[-1]
ai = val("laporan_terindikasi_ai_kumulatif")
claim("C27", "Laju laporan penipuan ke IASC", f"≈{rate_all:,.0f}/hari (14 Jan–30 Nov 2026); ≈{rate_last:,.0f}/hari (Nov 2026)", "selisih kumulatif / hari", "Kontan, Tirto, MediaKompeten, Koran Manado (sekunder)")
claim("C28", "Porsi laporan terindikasi AI di IASC (s.d. Jun 2026)", f"{ai:,.0f} dari ≈{lap_jun:,.0f} ({ai/lap_jun*100:.2f}%)", "interpolasi linear penyebut", "Kontan Agu 2026 (sekunder)")
claim("C29", "Dana korban yang sudah dikembalikan dari dana diblokir", f"{val('dana_dikembalikan_kumulatif'):.2f}/{val('dana_diblokir_kumulatif'):.2f} Rp miliar = {val('dana_dikembalikan_kumulatif')/val('dana_diblokir_kumulatif')*100:.1f}%", "rasio", "Bisnis, Maklumat Des 2026 (sekunder)")
claim("C30", "Rekening diblokir dari rekening terverifikasi", f"{val('rekening_diblokir_kumulatif')/val('rekening_terverifikasi_kumulatif')*100:.1f}%", "rasio", "MediaKompeten, Bisnis (sekunder)")
claim("C31", "Corong GASA 2026: terpapar → rugi → melapor", f"{val('terpapar_upaya_penipuan_pct'):.0f}% → {val('rugi_finansial_pct'):.0f}% → {val('melapor_ke_otoritas_pct'):.0f}% korban melapor", "survei n=1.160 (estimasi)", "GASA 2026 via media (sekunder)")

a = apjii.pivot_table(index="generasi", columns="indikator", values="nilai", aggfunc="first")
gens = ["Gen Z", "Millennial", "Gen X", "Baby Boomers", "Pre Boomers"]
a = a.loc[gens]
# Cochran–Armitage: n_g ≈ 8.700 × porsi sampel × penetrasi (asumsi: pertanyaan untuk pengguna internet)
n_g = (8700 * a.porsi_sampel_pct/100 * a.penetrasi_internet_pct/100).round()
x_g = (n_g * a.fitur_anti_penipuan_terpenting_pct/100).round(); sc = np.arange(len(gens))
N, X_ = n_g.sum(), x_g.sum(); pbar = X_/N
T = np.sum(sc*(x_g - n_g*pbar)); varT = pbar*(1-pbar)*(np.sum(n_g*sc**2) - np.sum(n_g*sc)**2/N)
zCA = T/np.sqrt(varT); pCA = 2*(1-stats.norm.cdf(abs(zCA)))
display(pd.DataFrame({"n≈": n_g, "anti_penipuan_%": a.fitur_anti_penipuan_terpenting_pct}))
claim("C32", "Gradien naik: generasi lebih tua lebih sering memilih fitur anti-penipuan sebagai terpenting (APJII 2026); belum signifikan pada α=5%", f"Gen Z {a.loc['Gen Z','fitur_anti_penipuan_terpenting_pct']}% → Pre Boomer {a.loc['Pre Boomers','fitur_anti_penipuan_terpenting_pct']}%; Cochran–Armitage z={zCA:.2f}, p={pCA:.3f} (n per generasi diaproksimasi)", "Cochran–Armitage trend test", "APJII 2026 hlm 10, 24, 44")
pen_ = apjii[apjii.indikator.str.startswith("kasus_keamanan_penipuan_online")].set_index("indikator").nilai
claim("C33", "Responden APJII yang mengalami penipuan online (laporan diri)", f"{pen_['kasus_keamanan_penipuan_online_2025_pct']}% (2025) → {pen_['kasus_keamanan_penipuan_online_2026_pct']}% (2026); 'tidak tahu/tidak pernah' 41,4% → 63,3%", "deskriptif (perubahan bisa karena kuesioner)", "APJII 2026 hlm 37")
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))
ax = axes[0]
f = [("Pernah jadi sasaran penipuan", val("terpapar_upaya_penipuan_pct")), ("Rugi finansial", val("rugi_finansial_pct")), ("Melapor ke otoritas", val("melapor_ke_otoritas_pct"))]
for i, (lab, v_) in enumerate(f):
    ax.barh(-i, v_, color=[NAVY, TEAL, TERRA][i]); ax.text(v_ + 1, -i, f"{v_:.0f}%", va="center", fontweight="bold")
ax.set_yticks([0, -1, -2], [x[0] for x in f]); ax.set_xlim(0, 85)
ax.set_title("Survei GASA 2026: hanya 3% korban yang melapor\n(IASC: 1.379 laporan AI tercatat = batas bawah)")
ax = axes[1]
ax.bar(gens, a.fitur_anti_penipuan_terpenting_pct, color=[GREY, GREY, GREY, TERRA, TERRA])
for i, v_ in enumerate(a.fitur_anti_penipuan_terpenting_pct): ax.text(i, v_ + .3, f"{v_}%", ha="center")
ax.set(ylim=(20, 31), ylabel="% memilih fitur anti-penipuan sebagai terpenting", title=f"APJII 2026: gradien naik menurut usia generasi\nCochran–Armitage p={pCA:.3f} (n diaproksimasi; belum signifikan 5%)")
ax.tick_params(axis="x", labelsize=8); savefig("fig08_gunung_es_dan_permintaan_fitur")
""")

md(r"""
### 4c. Sebaran minat "penipuan online" per provinsi (eksploratif)
Korelasi Spearman antara indeks Google Trends per provinsi (34 provinsi versi Google) dan indikator BPS 2025, untuk 32 provinsi dengan batas tetap. Analisis ini **eksploratif**: minat pencarian bukan ukuran jumlah korban.
""")

code(r"""
gt = pd.read_csv(DATA/"raw"/"google_trends"/"trends_penipuan_online_by_province.csv")
gt["provinsi"] = gt.geoName.replace({"Daerah Istimewa Yogyakarta": "DI Yogyakarta", "Daerah Khusus Ibukota Jakarta": "DKI Jakarta",
                                    "Kepulauan Bangka Belitung": "Kep. Bangka Belitung"})
gt = gt[~gt.provinsi.isin(["Papua", "Papua Barat"])].set_index("provinsi")["penipuan online"]
jj = prov.join(gt.rename("gt_penipuan"), how="inner")
cors = {c: stats.spearmanr(jj.gt_penipuan, jj[c]) for c in ["internet_pct", "internet_penduduk_pct", "rekening_pct", "IKDL"]}
display(pd.DataFrame({c: dict(rho=v[0], p=v[1]) for c, v in cors.items()}).T.round(3))
claim("C34", "Minat 'penipuan online' (GT) vs akses internet lansia per provinsi", f"rho={cors['internet_pct'][0]:.2f}, p={cors['internet_pct'][1]:.3f}, n={len(jj)}", "Spearman (eksploratif)", "Google Trends + BPS 2025")
""")

md(r"""
---
# Bagian IV · Solusi dan Kesimpulan (40%)
## RQ5. Matriks bukti → solusi → aktor
Setiap solusi di bawah ditautkan ke temuan (ID klaim). Target di kolom terakhir adalah **usulan tim**, bukan data.
""")

code(r"""
lans_pop = 287.89 * 0.1193   # juta; asumsi: populasi APJII 2026 × % lansia BPS 2025 (perkiraan kasar)
on, hp = lans_pop * lan[2025]/100, lans_pop * k.loc["Total", "hp_pakai_pct"]/100
claim("C35", "Perkiraan kasar jumlah lansia online & pengguna HP", f"≈{on:.1f} juta online; ≈{hp:.1f} juta memakai HP (dari ≈{lans_pop:.1f} juta lansia)", "perkalian proporsi (asumsi populasi APJII 2026)", "BPS 2025 + APJII 2026")
top5 = ", ".join(top.index[:5])
M = pd.DataFrame([
  ["Lansia sudah online cepat (C01–C04), HP lebih luas dari internet (C11)", "Keluarga", "Protokol Stop–Telepon Balik–Tanya + safe word keluarga; sasar juga lansia pengguna HP tanpa internet (panggilan suara)", "Kartu keluarga dibagikan di grup WA keluarga; ukur lewat survei kecil"],
  ["Akses keuangan jauh melampaui pemahaman (C15–C19)", "OJK & bank", "Edukasi risiko dalam alur pembukaan rekening/aplikasi lansia; Trusted Contact & cooling-off transfer pertama", "Selisih inklusi–literasi 51–79 turun di SNLIK berikutnya"],
  [f"Provinsi prioritas IKDL (C20–C22): {top5}", "Pemda, Posyandu Lansia, PKK", "Simulasi 10–15 menit di Posyandu Lansia, dimulai dari provinsi prioritas & lansia tinggal sendiri", "Cakupan Posyandu Lansia di provinsi prioritas"],
  ["Minat media sintetis melonjak (C26), modus AI terbanyak = deepfake tokoh publik (OJK)", "Platform & Komdigi", "Label/provenance konten AI berbahasa Indonesia; verifikasi pengiklan finansial", "Porsi iklan finansial terverifikasi"],
  ["Hanya 3% korban melapor (C31), pemulihan dana 22% (C29)", "OJK-IASC, Polri", "Kanal lapor via telepon dengan operator manusia; percepat blokir lintas bank", "Tingkat lapor & rasio pemulihan dana"],
  ["Senior paling menginginkan fitur anti-penipuan (C32)", "Platform (WA, bank, operator)", "Mode 'HP Aman Lansia' default: blokir panggilan spam, peringatan nomor asing, limit transfer", "Adopsi fitur oleh pengguna 60+"],
], columns=["Temuan data", "Aktor", "Solusi", "Indikator keberhasilan (usulan)"])
display(M)
M.to_csv(EXP/"matriks_bukti_solusi.csv", index=False)
""")

code(r"""
out = prov[["IKDL", "E", "S", "rank", "rank_p05", "rank_p95", "p_top10", "klaster"] + E_cols + S_cols + ["internet_penduduk_pct", "internet_lb", "internet_ub", "internet_rse"]]
out.sort_values("rank").round(4).to_csv(PROC/"provinsi_2025_master_ikdl.csv")
trend.round(4).to_csv(PROC/"tren_internet_lansia_provinsi_2021_2025.csv", index=False)
trt.round(5).to_csv(PROC/"google_trends_uji_tren.csv")
with open(EXP/"CLAIMS_REGISTER.md", "w", encoding="utf-8") as fh:
    fh.write("# Claims Register · KIS ANAVA #21\n\nDihasilkan otomatis oleh `notebooks/01_analisis_lansia_penipuan_ai.ipynb`. "
             "Status sumber: lihat `DATASETS.md` (primer-unduhan vs sekunder-media).\n\n| ID | Klaim | Nilai | Metode | Sumber |\n|---|---|---|---|---|\n")
    for c in CLAIMS: fh.write(f"| {c['id']} | {c['klaim']} | {c['nilai']} | {c['metode']} | {c['sumber']} |\n")
json.dump(CLAIMS, open(EXP/"claims.json", "w"), ensure_ascii=False, indent=1)
print(len(CLAIMS), "klaim ditulis; figur:", sorted(p.name for p in FIG.glob("*.png")))
""")

md(r"""
## Kesimpulan untuk poster (ringkas)
1. **Mereka tidak tertinggal.** Akses internet lansia naik sekitar 2,4 kali dalam 4 tahun, dengan tren signifikan di hampir semua provinsi. Provinsi yang tertinggal justru tumbuh lebih cepat (konvergensi β).
2. **Tetapi akses melaju lebih cepat daripada pemahaman.** Usia 51–79 hampir semuanya sudah memakai produk keuangan, sementara literasinya tertinggal sekitar 30 poin.
3. **Risiko tersebar, bukan regional.** Provinsi dengan paparan dan kerentanan tinggi bisa diidentifikasi, dan peringkatnya tahan terhadap bobot alternatif serta galat sampling. Tidak ada pengelompokan spasial yang signifikan, jadi penargetan perlu per provinsi.
4. **Ancaman tumbuh, tapi pencatatannya tertinggal.** Minat pada video/suara AI melonjak sementara hanya sekitar 3% korban yang melapor. Angka resmi kasus AI adalah batas bawah.
5. **Kita yang terlambat melindungi.** Generasi senior cenderung lebih sering memilih fitur anti-penipuan sebagai yang terpenting (gradien naik, belum signifikan 5%), sehingga perlindungan perlu dibangun di sistem, bukan dibebankan ke lansia.

Lihat `exports/CLAIMS_REGISTER.md` untuk angka final dan sumbernya.
""")

nb = nbf.v4.new_notebook(); nb["cells"] = C
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
os.makedirs(os.path.join(ROOT, "notebooks"), exist_ok=True)
path = os.path.join(ROOT, "notebooks", "01_analisis_lansia_penipuan_ai.ipynb")
nbf.write(nb, path); print("tulis", path, len(C), "sel")
