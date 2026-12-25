# Peta kebutuhan perlindungan lansia per provinsi. Jalankan dari folder utama proyek.
# Hasil gambarnya: analysis/figures/fig17_peta_kebutuhan_lansia.png
import json,csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch,Patch
from matplotlib.lines import Line2D
g=json.load(open("analysis/data/raw/geo/provinsi_38.geojson"))
fix={"Daerah Istimewa Yogyakarta":"DI Yogyakarta","Kepulauan Bangka Belitung":"Kep. Bangka Belitung"}
tip={r["provinsi"]:r["tipologi"] for r in csv.DictReader(open("analysis/data/processed/provinsi_2025_tipologi_klastering.csv"))}
col={"T3":"#f47230","T2":"#257de0","T1":"#cfcfcf","Khusus: paparan sangat tinggi":"#8f7ae6","Khusus: akses sangat rendah":"#8f7ae6"}
fig,ax=plt.subplots(figsize=(15,7.6),dpi=160); n=0
for f in g["features"]:
    p=fix.get(f["properties"]["PROVINSI"],f["properties"]["PROVINSI"]); c=f["geometry"]["coordinates"]
    if f["geometry"]["type"]=="Polygon": c=[c]
    V=[];C=[]
    for poly in c:
        for r in poly:
            V+=[q[:2] for q in r]; C+=[Path.MOVETO]+[Path.LINETO]*(len(r)-2)+[Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(V,C),fc=col[tip[p]],ec="white",lw=.5)); n+=1
assert n==38
pins=[("1 DI Yogyakarta",110.42,-7.9,109.0,-10.0),("2 Kepulauan Riau",104.45,1.05,106.2,3.0),("3 Kalimantan Selatan",115.4,-3.0,119.0,-5.15),
("4 Kalimantan Timur",116.4,.5,119.2,2.6),("5 Sulawesi Tenggara",122.1,-4.0,127.6,-5.5),("6 Sumatera Barat",100.5,-.8,97.6,-3.2),
("7 Nusa Tenggara Barat",117.6,-8.7,117.0,-10.4),("8 Kalimantan Tengah",113.4,-1.6,110.5,-4.2)]
rk={"DI Yogyakarta":"T3","Kalimantan Selatan":"T3","Nusa Tenggara Barat":"T3"}
for t,x,y,lx,ly in pins:
    k,nm=t.split(" ",1); cc=col["T3"] if nm in rk else col["T2"]; assert tip[nm]==("T3" if nm in rk else "T2")
    ax.plot([x,lx],[y,ly],color="#333",lw=.9,zorder=5)
    ax.text(x,y,k,ha="center",va="center",fontsize=11,fontweight="bold",color="white",zorder=7,bbox=dict(boxstyle="circle,pad=.28",fc="#1a1a1a",ec="white",lw=1.2))
    ax.text(lx,ly,nm,ha="center",va="center",fontsize=12,color="#1a1a1a",zorder=8,bbox=dict(boxstyle="round,pad=.3",fc="white",ec=cc,lw=1.8))
for t,x,y in [("Jawa Tengah",110.9,-6.0),("Jawa Timur",114.1,-6.4),("DKI Jakarta:\nHP dan internet tertinggi",102.0,-8.6),("Papua: pemilik\nrekening tertinggi",139.6,-.7),("Papua Pegunungan:\nakses terendah",143.6,-4.2),("Papua Tengah",134.9,-5.0),("Papua Selatan",143.0,-7.0)]:
    ax.text(x,y,t,ha="center",va="center",fontsize=9.5,color="#1a1a1a",zorder=8,bbox=dict(boxstyle="round,pad=.15",fc="white",ec="none",alpha=.8))
H=[Patch(fc=col["T3"],label="Kerentanan tinggi (5 provinsi): pendampingan"),Patch(fc=col["T2"],label="Paparan tinggi (11): atur HP aman"),Patch(fc=col["T1"],label="Sedang (17): KASIH umum"),
Patch(fc=col["Khusus: paparan sangat tinggi"],label="Khusus (5): polanya beda, dibaca sendiri"),
Line2D([],[],marker="o",ls="",mfc="#1a1a1a",mec="white",ms=12,label="8 provinsi yang didahulukan")]
ax.plot([106.8,103.6],[-6.3,-7.95],color="#333",lw=.9,zorder=5)
ax.legend(handles=H,loc="upper right",fontsize=11.5,frameon=False,ncol=2,bbox_to_anchor=(1,1.0))
ax.set_xlim(94.5,145.5); ax.set_ylim(-13.2,10.6); ax.set_aspect(1); ax.axis("off")
ax.text(94.8,-12.9,"Dihitung dari persentase lansia di tiap provinsi, bukan jumlah orangnya. Peta menunjukkan potensi risiko, bukan jumlah korban.\nSumber: BPS, Statistik Penduduk Lanjut Usia 2025, diolah.",fontsize=10,color="#555")
for keluaran in ["11_Peta_Kebutuhan_Lansia_per_Provinsi.png","analysis/figures/fig17_peta_kebutuhan_lansia.png"]:
    fig.savefig(keluaran,bbox_inches="tight",facecolor="white")
