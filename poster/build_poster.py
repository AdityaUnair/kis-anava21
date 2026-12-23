#!/usr/bin/env python3
"""
Generator Poster Infografis KIS ANAVA #21 UGM
Ukuran final: A3 Portrait 300 ppi (3508 x 4961 px)
Desain logis: 1754 x 2481 px @2x -> crop tepat 3508 x 4961 px, metadata 300 dpi.
Semua grafik dan peta 38 provinsi Indonesia dibangun langsung dari dataset terverifikasi.
"""

import json
import math
import os
import subprocess
from pathlib import Path

import geopandas as gpd
import pandas as pd
from PIL import Image

ROOT = Path("/Users/adit/Downloads/ANAVA")
DATA_PROC = ROOT / "analysis" / "data" / "processed"
DATA_RAW = ROOT / "analysis" / "data" / "raw"
OUT_DIR = ROOT / "poster"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_PATH = OUT_DIR / "KIS_ANAVA21_Poster_A3.html"
PNG_RAW_PATH = Path("/tmp/kis_anava21_raw.png")
PNG_FINAL_PATH = OUT_DIR / "KIS_ANAVA21_Poster_A3_300ppi.png"


def fmt_id(val, decimals=2):
    return f"{val:.{decimals}f}".replace(".", ",")


# ---------------------------------------------------------------------------
# 1. Bespoke Original Editorial SVG Illustration (Header)
#    Dignified elderly hand holding a smartphone; video call of "grandchild"
#    fracturing diagonally into terracotta pixels + synthetic audio waveform.
# ---------------------------------------------------------------------------
def build_hero_illustration_svg() -> str:
    return """<svg viewBox="0 0 540 310" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustrasi vektor orisinal tangan lansia memegang ponsel dengan panggilan video yang pecah menjadi piksel dan gelombang suara buatan AI">
  <defs>
    <clipPath id="screenClip">
      <rect x="210" y="34" width="144" height="226" rx="14"/>
    </clipPath>
    <clipPath id="realHalf">
      <polygon points="210,34 316,34 252,260 210,260"/>
    </clipPath>
    <clipPath id="fakeHalf">
      <polygon points="316,34 354,34 354,260 252,260"/>
    </clipPath>
    <linearGradient id="bgCard" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#13294B"/>
      <stop offset="100%" stop-color="#0B192E"/>
    </linearGradient>
    <linearGradient id="screenWarm" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#27476E"/>
      <stop offset="100%" stop-color="#17304F"/>
    </linearGradient>
    <linearGradient id="screenGlitch" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4A1F24"/>
      <stop offset="100%" stop-color="#231424"/>
    </linearGradient>
  </defs>

  <!-- Editorial dark maritime canvas backdrop -->
  <rect x="0" y="0" width="540" height="310" rx="18" fill="url(#bgCard)"/>

  <!-- Subtle ATLAS compass/latitude arcs -->
  <g fill="none" stroke="#F6F2E9" opacity="0.09" stroke-width="1">
    <circle cx="282" cy="152" r="120" stroke-dasharray="4 6"/>
    <circle cx="282" cy="152" r="168"/>
    <circle cx="282" cy="152" r="218" stroke-dasharray="2 8"/>
    <line x1="36" y1="152" x2="504" y2="152" stroke-dasharray="3 7"/>
    <line x1="282" y1="18" x2="282" y2="294" stroke-dasharray="3 7"/>
  </g>

  <!-- Floating synthetic audio waveform on the right -->
  <g transform="translate(384, 72)">
    <rect x="-10" y="-22" width="142" height="106" rx="12" fill="#183254" stroke="#E07A5F" stroke-opacity="0.45" stroke-width="1.2"/>
    <text x="4" y="-4" fill="#F2B8A2" font-family="Avenir Next, Helvetica Neue, sans-serif" font-size="10.5" font-weight="700" letter-spacing="0.08em">SUARA TIRUAN AI</text>
    <!-- Waveform bars -->
    <g fill="#E06346">
      <rect x="4" y="34" width="5" height="16" rx="2.5"/>
      <rect x="13" y="24" width="5" height="36" rx="2.5"/>
      <rect x="22" y="12" width="5" height="60" rx="2.5"/>
      <rect x="31" y="28" width="5" height="28" rx="2.5"/>
      <rect x="40" y="18" width="5" height="48" rx="2.5" fill="#E6A94C"/>
      <rect x="49" y="8" width="5" height="68" rx="2.5" fill="#E6A94C"/>
      <rect x="58" y="22" width="5" height="40" rx="2.5"/>
      <rect x="67" y="30" width="5" height="24" rx="2.5"/>
      <rect x="76" y="14" width="5" height="56" rx="2.5" fill="#E6A94C"/>
      <rect x="85" y="24" width="5" height="36" rx="2.5"/>
      <rect x="94" y="32" width="5" height="20" rx="2.5"/>
      <rect x="103" y="20" width="5" height="44" rx="2.5"/>
      <rect x="112" y="35" width="5" height="14" rx="2.5"/>
    </g>
    <!-- Signal connection dashed line to phone -->
    <line x1="-10" y1="36" x2="-30" y2="36" stroke="#E06346" stroke-width="1.5" stroke-dasharray="3 3"/>
    <circle cx="-30" cy="36" r="3.5" fill="#E06346"/>
  </g>

  <!-- Floating speech bubble / scam urgency cue on left -->
  <g transform="translate(14, 62)">
    <rect x="0" y="0" width="166" height="74" rx="12" fill="#F6F2E9"/>
    <polygon points="166,32 178,38 166,44" fill="#F6F2E9"/>
    <circle cx="17" cy="20" r="5" fill="#C4482E"/>
    <text x="28" y="24" fill="#A2341E" font-family="Avenir Next, Helvetica Neue, sans-serif" font-size="10.2" font-weight="800" letter-spacing="0.06em">PANGGILAN MASUK</text>
    <text x="13" y="44" fill="#0F213B" font-family="Charter, Georgia, serif" font-size="13" font-weight="700">"Mbah, tolong transfer</text>
    <text x="13" y="61" fill="#0F213B" font-family="Charter, Georgia, serif" font-size="13" font-weight="700">sekarang, darurat..."</text>
  </g>

  <!-- Subtle floating fractured pixels escaping screen on right -->
  <g>
    <rect x="366" y="176" width="13" height="13" rx="2" fill="#C4482E" opacity="0.95"/>
    <rect x="384" y="192" width="9" height="9" rx="1.5" fill="#E6A94C" opacity="0.85"/>
    <rect x="372" y="207" width="11" height="11" rx="2" fill="#E06346" opacity="0.7"/>
    <rect x="398" y="178" width="7" height="7" rx="1" fill="#F6F2E9" opacity="0.45"/>
    <rect x="406" y="200" width="14" height="14" rx="2" fill="#C4482E" opacity="0.55"/>
    <rect x="389" y="220" width="8" height="8" rx="1" fill="#E6A94C" opacity="0.65"/>
    <rect x="424" y="187" width="8" height="8" rx="1.5" fill="#E06346" opacity="0.4"/>
  </g>

  <!-- Elderly hand & sleeve (warm stylized editorial vector, back fingers behind phone) -->
  <g>
    <!-- Soft knit batik/cardigan sleeve cuff entering from bottom-left -->
    <path d="M 64,310 C 86,262 128,236 178,224 L 222,276 L 194,310 Z" fill="#1C6B61"/>
    <path d="M 94,310 C 110,275 142,253 184,242" fill="none" stroke="#F6F2E9" stroke-width="2" opacity="0.35" stroke-dasharray="5 5"/>
    <!-- Palm & wrist -->
    <path d="M 152,248 C 166,214 192,190 218,184 L 234,264 C 228,284 206,300 180,310 L 136,310 Z" fill="#D9A882"/>
    <!-- Gentle elderly wrist lines -->
    <path d="M 164,254 C 174,250 186,252 194,258" fill="none" stroke="#B6805B" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 170,264 C 180,260 190,263 197,269" fill="none" stroke="#B6805B" stroke-width="1.3" stroke-linecap="round"/>
    <!-- Right-side fingertips wrapping behind/around phone edge -->
    <rect x="352" y="128" width="22" height="19" rx="9" fill="#CE9B74"/>
    <rect x="352" y="152" width="24" height="19" rx="9" fill="#D9A882"/>
    <rect x="352" y="176" width="22" height="19" rx="9" fill="#CE9B74"/>
    <rect x="350" y="200" width="19" height="17" rx="8" fill="#C4916B"/>
    <!-- Subtle knuckle crease on fingers -->
    <line x1="364" y1="133" x2="364" y2="142" stroke="#AE7A56" stroke-width="1.2" stroke-linecap="round"/>
    <line x1="366" y1="157" x2="366" y2="166" stroke="#AE7A56" stroke-width="1.2" stroke-linecap="round"/>
    <line x1="364" y1="181" x2="364" y2="190" stroke="#AE7A56" stroke-width="1.2" stroke-linecap="round"/>
  </g>

  <!-- Smartphone body -->
  <g>
    <rect x="200" y="20" width="164" height="260" rx="22" fill="#081324" stroke="#E8DFCE" stroke-width="3"/>
    <!-- Speaker pill -->
    <rect x="262" y="26" width="40" height="4" rx="2" fill="#3B5373"/>
    <!-- Screen base -->
    <rect x="210" y="34" width="144" height="226" rx="14" fill="url(#screenWarm)"/>

    <!-- Screen Content inside clip -->
    <g clip-path="url(#screenClip)">
      <!-- Left REAL half: warm human portrait of grandchild -->
      <g clip-path="url(#realHalf)">
        <rect x="210" y="34" width="144" height="226" fill="url(#screenWarm)"/>
        <!-- Soft halo -->
        <circle cx="282" cy="116" r="48" fill="#F6F2E9" opacity="0.1"/>
        <!-- Shoulders -->
        <path d="M 232,212 C 232,174 252,158 282,158 C 312,158 332,174 332,212 L 332,240 L 232,240 Z" fill="#E8DFCE"/>
        <!-- Neck -->
        <rect x="271" y="140" width="22" height="22" rx="8" fill="#E0B18B"/>
        <!-- Face -->
        <ellipse cx="282" cy="114" rx="29" ry="34" fill="#E7BC98"/>
        <!-- Hair -->
        <path d="M 252,110 C 250,82 268,72 286,74 C 306,76 314,90 312,112 C 306,96 294,89 278,90 C 266,91 258,99 252,110 Z" fill="#1C2C44"/>
        <!-- Gentle smiling eye & mouth (left side visible) -->
        <circle cx="271" cy="112" r="2.7" fill="#1C2C44"/>
        <path d="M 264,104 C 268,101 273,101 276,103" fill="none" stroke="#1C2C44" stroke-width="1.8" stroke-linecap="round"/>
        <path d="M 271,127 C 276,132 284,132 289,128" fill="none" stroke="#9B563E" stroke-width="2" stroke-linecap="round"/>
      </g>

      <!-- Right FAKE/DEEPFAKE half: fractured terracotta wireframe & pixel grid -->
      <g clip-path="url(#fakeHalf)">
        <rect x="210" y="34" width="144" height="226" fill="url(#screenGlitch)"/>
        <!-- Glitch pixel matrix -->
        <g opacity="0.9">
          <rect x="282" y="76" width="14" height="14" fill="#C4482E"/>
          <rect x="298" y="84" width="16" height="16" fill="#E06346"/>
          <rect x="316" y="92" width="12" height="12" fill="#E6A94C"/>
          <rect x="276" y="96" width="18" height="14" fill="#E8A287"/>
          <rect x="296" y="104" width="15" height="15" fill="#C4482E"/>
          <rect x="314" y="110" width="18" height="14" fill="#9E2F1E"/>
          <rect x="280" y="116" width="14" height="16" fill="#E6A94C"/>
          <rect x="296" y="122" width="20" height="14" fill="#E06346"/>
          <rect x="320" y="128" width="12" height="12" fill="#C4482E"/>
          <rect x="272" y="138" width="16" height="14" fill="#C4482E"/>
          <rect x="292" y="142" width="18" height="16" fill="#9E2F1E"/>
          <rect x="314" y="148" width="16" height="14" fill="#E6A94C"/>
          <rect x="266" y="162" width="24" height="18" fill="#E06346"/>
          <rect x="294" y="164" width="22" height="18" fill="#C4482E"/>
          <rect x="320" y="168" width="20" height="16" fill="#7D1E14"/>
          <rect x="260" y="186" width="28" height="18" fill="#C4482E"/>
          <rect x="292" y="188" width="24" height="20" fill="#E6A94C" opacity="0.75"/>
          <rect x="320" y="190" width="18" height="18" fill="#E06346"/>
        </g>
        <!-- Digital scanlines -->
        <g stroke="#F6F2E9" stroke-opacity="0.16" stroke-width="1">
          <line x1="250" y1="68" x2="354" y2="68"/>
          <line x1="250" y1="88" x2="354" y2="88"/>
          <line x1="250" y1="108" x2="354" y2="108"/>
          <line x1="250" y1="128" x2="354" y2="128"/>
          <line x1="250" y1="148" x2="354" y2="148"/>
          <line x1="250" y1="168" x2="354" y2="168"/>
          <line x1="250" y1="188" x2="354" y2="188"/>
        </g>
      </g>

      <!-- Crisp glowing diagonal fracture seam -->
      <line x1="316" y1="34" x2="252" y2="260" stroke="#F6F2E9" stroke-width="2.5"/>
      <line x1="319" y1="34" x2="255" y2="260" stroke="#E06346" stroke-width="2" opacity="0.85"/>

      <!-- Call UI header bar -->
      <rect x="218" y="42" width="128" height="22" rx="11" fill="#081324" fill-opacity="0.72"/>
      <circle cx="230" cy="53" r="3.5" fill="#E06346"/>
      <text x="239" y="56.5" fill="#F6F2E9" font-family="Avenir Next, Helvetica Neue, sans-serif" font-size="9.5" font-weight="700">VIDEO CALL · "CUCU"</text>

      <!-- Bottom call controls bar -->
      <rect x="210" y="216" width="144" height="44" fill="#081324" fill-opacity="0.82"/>
      <circle cx="246" cy="238" r="12" fill="#2A4465"/>
      <path d="M 242,238 h 8 M 246,234 v 8" stroke="#F6F2E9" stroke-width="1.6" opacity="0.7"/>
      <!-- Red hang-up icon (visual anchor for "Tutup dulu") -->
      <circle cx="282" cy="238" r="14" fill="#C4482E"/>
      <path d="M 274,240 C 278,235 286,235 290,240" fill="none" stroke="#F6F2E9" stroke-width="2.4" stroke-linecap="round"/>
      <circle cx="318" cy="238" r="12" fill="#2A4465"/>
      <rect x="314" y="234" width="8" height="8" rx="1.5" fill="none" stroke="#F6F2E9" stroke-width="1.5" opacity="0.7"/>
    </g>

    <!-- Bottom home indicator -->
    <rect x="258" y="268" width="48" height="4" rx="2" fill="#52698A"/>
  </g>

  <!-- Thumb wrapping over left bezel (foreground) -->
  <g>
    <path d="M 186,196 C 202,188 222,190 226,204 C 229,215 215,228 194,232 L 176,222 Z" fill="#E1B28C"/>
    <!-- Thumbnail & crease -->
    <ellipse cx="215" cy="204" rx="7" ry="5.5" transform="rotate(-12 215 204)" fill="#F0CEB3" opacity="0.8"/>
    <path d="M 196,204 C 200,210 201,216 198,221" fill="none" stroke="#BA8560" stroke-width="1.4" stroke-linecap="round"/>
  </g>

  <!-- Bottom-right micro caption badge -->
  <g transform="translate(376, 252)">
    <rect x="0" y="0" width="148" height="36" rx="8" fill="#183254" stroke="#F6F2E9" stroke-opacity="0.18"/>
    <text x="10" y="15" fill="#F6F2E9" font-family="Avenir Next, Helvetica Neue, sans-serif" font-size="9.2" font-weight="700" opacity="0.88">ILUSTRASI VEKTOR ORISINAL</text>
    <text x="10" y="28" fill="#E8A287" font-family="Avenir Next, Helvetica Neue, sans-serif" font-size="9" font-weight="600">Bukan gambar buatan AI</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# 2. Chart L1: Dual-Line Convergence Area Chart (BPS 2021-2025)
# ---------------------------------------------------------------------------
def build_chart_l1() -> str:
    years = [2021, 2022, 2023, 2024, 2025]
    lansia = [14.10, 19.42, 22.87, 26.42, 34.13]
    penduduk = [None, 66.48, 69.21, 72.78, 77.63]

    W, H = 490, 210
    ml, mr, mt, mb = 36, 72, 22, 28
    pw, ph = W - ml - mr, H - mt - mb

    def x_pos(i):
        return ml + i * (pw / 4.0)

    def y_pos(v):
        return mt + ph * (1.0 - v / 100.0)

    # Shaded gap polygon (2022-2025)
    top_pts = [f"{x_pos(i):.1f},{y_pos(penduduk[i]):.1f}" for i in range(1, 5)]
    bot_pts = [f"{x_pos(i):.1f},{y_pos(lansia[i]):.1f}" for i in range(4, 0, -1)]
    gap_poly = " ".join(top_pts + bot_pts)

    pend_line = " ".join(f"{x_pos(i):.1f},{y_pos(penduduk[i]):.1f}" for i in range(1, 5))
    lan_line = " ".join(f"{x_pos(i):.1f},{y_pos(lansia[i]):.1f}" for i in range(5))

    grid = []
    for tick in [0, 25, 50, 75, 100]:
        yy = y_pos(tick)
        stroke = "#0F213B" if tick == 0 else "#D6CEBF"
        dash = "" if tick == 0 else 'stroke-dasharray="3 3"'
        grid.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{W-mr}" y2="{yy:.1f}" stroke="{stroke}" stroke-width="{1.2 if tick==0 else 0.9}" {dash}/>')
        grid.append(f'<text x="{ml-7}" y="{yy+3.5:.1f}" text-anchor="end" fill="#5A6678" font-size="10.5" font-weight="600">{tick}%</text>')

    x_labels = []
    for i, yr in enumerate(years):
        xx = x_pos(i)
        x_labels.append(f'<text x="{xx:.1f}" y="{H-7}" text-anchor="middle" fill="#374458" font-size="11.5" font-weight="700">{yr}</text>')

    # Points & labels
    lan_dots = []
    for i, v in enumerate(lansia):
        xx, yy = x_pos(i), y_pos(v)
        r = 5.5 if i == 4 else 4.0
        lan_dots.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r}" fill="#C4482E" stroke="#FDFBF6" stroke-width="1.8"/>')
        if i == 0:
            lan_dots.append(f'<text x="{xx+5:.1f}" y="{yy-10:.1f}" text-anchor="start" fill="#A2341E" font-size="11.5" font-weight="800">{fmt_id(v)}%</text>')
        elif i == 3:
            lan_dots.append(f'<text x="{xx-4:.1f}" y="{yy+16:.1f}" text-anchor="middle" fill="#A2341E" font-size="10.5" font-weight="700">{fmt_id(v)}%</text>')
        elif i == 4:
            lan_dots.append(f'<text x="{xx+9:.1f}" y="{yy+4:.1f}" text-anchor="start" fill="#A2341E" font-size="13" font-weight="900">{fmt_id(v)}%</text>')
            lan_dots.append(f'<text x="{xx+9:.1f}" y="{yy+17:.1f}" text-anchor="start" fill="#A2341E" font-size="10" font-weight="700">Lansia 60+</text>')

    pend_dots = []
    for i in range(1, 5):
        v = penduduk[i]
        xx, yy = x_pos(i), y_pos(v)
        pend_dots.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{4.5 if i==4 else 3.5}" fill="#0F213B" stroke="#FDFBF6" stroke-width="1.5"/>')
        if i == 1:
            pend_dots.append(f'<text x="{xx:.1f}" y="{yy-9:.1f}" text-anchor="middle" fill="#0F213B" font-size="11" font-weight="700">{fmt_id(v)}%</text>')
        elif i == 4:
            pend_dots.append(f'<text x="{xx+9:.1f}" y="{yy+3:.1f}" text-anchor="start" fill="#0F213B" font-size="12.5" font-weight="800">{fmt_id(v)}%</text>')
            pend_dots.append(f'<text x="{xx+9:.1f}" y="{yy+16:.1f}" text-anchor="start" fill="#374458" font-size="10" font-weight="600">Penduduk 5+</text>')

    # Callout pill for +7.71 jump on 2024->2025 (placed cleanly away from gap text)
    x4, y4 = x_pos(3), y_pos(lansia[3])
    x5, y5 = x_pos(4), y_pos(lansia[4])
    midx = (x4 + x5) / 2.0 - 4
    midy = y5 - 24

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  {''.join(grid)}
  <!-- Shaded convergence gap -->
  <polygon points="{gap_poly}" fill="#0F213B" opacity="0.065"/>
  <text x="{x_pos(2.0):.1f}" y="{y_pos(54):.1f}" text-anchor="middle" fill="#475569" font-size="10" font-weight="600">Jarak menyempit:</text>
  <text x="{x_pos(2.0):.1f}" y="{y_pos(44):.1f}" text-anchor="middle" fill="#0F213B" font-size="10.2" font-weight="700">47,1 → 43,5 poin</text>

  <!-- Series lines -->
  <polyline points="{pend_line}" fill="none" stroke="#0F213B" stroke-width="2.6" stroke-linejoin="round"/>
  <polyline points="{lan_line}" fill="none" stroke="#C4482E" stroke-width="3.4" stroke-linejoin="round"/>

  <!-- Highlight 2024->2025 jump pill -->
  <rect x="{midx-38:.1f}" y="{midy-11:.1f}" width="76" height="19" rx="9.5" fill="#F8E5DF" stroke="#C4482E" stroke-width="1"/>
  <text x="{midx:.1f}" y="{midy+2:.1f}" text-anchor="middle" fill="#A2341E" font-size="10.2" font-weight="800">+7,71 poin</text>
  <line x1="{midx+6:.1f}" y1="{midy+8:.1f}" x2="{(x4+x5)/2+4:.1f}" y2="{(y4+y5)/2-3:.1f}" stroke="#C4482E" stroke-width="1" stroke-dasharray="2 2"/>

  {''.join(pend_dots)}
  {''.join(lan_dots)}
  {''.join(x_labels)}
</svg>"""


# ---------------------------------------------------------------------------
# 3. Chart L2: Editorial Dumbbell Chart (SNLIK 2026)
# ---------------------------------------------------------------------------
def build_chart_l2() -> str:
    df = pd.read_csv(DATA_PROC / "compiled_snlik_umur.csv")
    d26 = df[(df["tahun"] == 2026) & (df["kelompok_umur"] != "nasional")].copy()
    order = ["15-17", "18-25", "26-35", "36-50", "51-79"]
    rows = []
    for grp in order:
        r = d26[d26["kelompok_umur"] == grp].iloc[0]
        rows.append((grp.replace("-", "–"), float(r["literasi_pct"]), float(r["inklusi_pct"])))

    W, H = 490, 210
    ml, mr, mt, mb = 56, 62, 34, 24
    pw = W - ml - mr
    xmin, xmax = 45.0, 100.0

    def x_pos(v):
        return ml + (v - xmin) / (xmax - xmin) * pw

    parts = []
    # Legend at top
    parts.append(f'<circle cx="{ml+5}" cy="12" r="5" fill="#C4482E"/>')
    parts.append(f'<text x="{ml+15}" y="16" fill="#374458" font-size="11" font-weight="700">Literasi (paham)</text>')
    parts.append(f'<circle cx="{ml+135}" cy="12" r="5" fill="#0E6359"/>')
    parts.append(f'<text x="{ml+145}" y="16" fill="#374458" font-size="11" font-weight="700">Inklusi (memakai)</text>')
    parts.append(f'<text x="{W-6}" y="16" text-anchor="end" fill="#5A6678" font-size="10.5" font-weight="700">Selisih (poin)</text>')

    # Vertical grid ticks
    for tick in [50, 75, 100]:
        xx = x_pos(tick)
        parts.append(f'<line x1="{xx:.1f}" y1="{mt-6}" x2="{xx:.1f}" y2="{H-mb}" stroke="#DED7C8" stroke-width="0.9" stroke-dasharray="3 3"/>')
        parts.append(f'<text x="{xx:.1f}" y="{H-7}" text-anchor="middle" fill="#5A6678" font-size="10.5" font-weight="600">{tick}%</text>')

    row_h = (H - mt - mb) / len(rows)
    for idx, (lbl, lit, ink) in enumerate(rows):
        cy = mt + idx * row_h + row_h / 2.0
        gap = ink - lit
        is_target = (lbl == "51–79")
        is_ref = (lbl == "26–35")

        if is_target:
            parts.append(f'<rect x="2" y="{cy-row_h/2+1:.1f}" width="{W-4}" height="{row_h-2:.1f}" rx="8" fill="#F8E5DF" stroke="#C4482E" stroke-opacity="0.45" stroke-width="1"/>')

        x1, x2 = x_pos(lit), x_pos(ink)
        # Connecting bar
        bar_col = "#C4482E" if is_target else "#B5ADA0"
        bar_h = 5.5 if is_target else 3.0
        parts.append(f'<line x1="{x1:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{cy:.1f}" stroke="{bar_col}" stroke-width="{bar_h}" stroke-opacity="{0.7 if is_target else 0.75}" stroke-linecap="round"/>')

        # Age label
        parts.append(f'<text x="{ml-10}" y="{cy+4:.1f}" text-anchor="end" fill="{"#A2341E" if is_target else "#374458"}" font-size="{12.5 if is_target else 11.5}" font-weight="{800 if is_target else 700}">{lbl}</text>')

        # Dots
        r_dot = 6.5 if is_target else 5.0
        parts.append(f'<circle cx="{x1:.1f}" cy="{cy:.1f}" r="{r_dot}" fill="#C4482E" stroke="#FDFBF6" stroke-width="1.6"/>')
        parts.append(f'<circle cx="{x2:.1f}" cy="{cy:.1f}" r="{r_dot}" fill="#0E6359" stroke="#FDFBF6" stroke-width="1.6"/>')

        # Value labels for 51-79 and 26-35
        if is_target:
            parts.append(f'<text x="{x1-9:.1f}" y="{cy+4:.1f}" text-anchor="end" fill="#A2341E" font-size="10.5" font-weight="800">{fmt_id(lit)}%</text>')
            parts.append(f'<text x="{x2+9:.1f}" y="{cy+4:.1f}" text-anchor="start" fill="#0E6359" font-size="10.5" font-weight="800">{fmt_id(ink)}%</text>')
        elif is_ref:
            parts.append(f'<text x="{x1-8:.1f}" y="{cy+3.5:.1f}" text-anchor="end" fill="#5A6678" font-size="9.5" font-weight="600">{fmt_id(lit,1)}%</text>')

        # Right-aligned gap badge
        if is_target:
            parts.append(f'<rect x="{W-56}" y="{cy-10:.1f}" width="50" height="20" rx="10" fill="#C4482E"/>')
            parts.append(f'<text x="{W-31}" y="{cy+4:.1f}" text-anchor="middle" fill="#FDFBF6" font-size="11.5" font-weight="900">{fmt_id(gap,1)}</text>')
        else:
            parts.append(f'<text x="{W-14}" y="{cy+4:.1f}" text-anchor="end" fill="{"#0F213B" if is_ref else "#5A6678"}" font-size="11.5" font-weight="{800 if is_ref else 700}">{fmt_id(gap,1)}</text>')

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  {''.join(parts)}
</svg>"""


# ---------------------------------------------------------------------------
# 4. Chart L3: Horizontal Exposure Bars + Wealth Disparity Callout (BPS 2025)
# ---------------------------------------------------------------------------
def build_chart_l3() -> str:
    W, H = 490, 206
    ml, mr = 104, 62
    pw = W - ml - mr

    def x_w(v):
        return (v / 100.0) * pw

    bars = [
        ("Memakai HP", 52.23, "#0F213B"),
        ("Punya rekening", 34.98, "#0E6359"),
        ("Akses internet", 34.13, "#C4482E"),
    ]

    parts = []
    # Top 3 bars
    y0 = 14
    bh = 22
    gap = 12
    for i, (lbl, val, col) in enumerate(bars):
        yy = y0 + i * (bh + gap)
        parts.append(f'<text x="{ml-10}" y="{yy+15}" text-anchor="end" fill="#0F213B" font-size="12" font-weight="700">{lbl}</text>')
        parts.append(f'<rect x="{ml}" y="{yy}" width="{pw}" height="{bh}" rx="5" fill="#EBE4D6"/>')
        parts.append(f'<rect x="{ml}" y="{yy}" width="{x_w(val):.1f}" height="{bh}" rx="5" fill="{col}"/>')
        parts.append(f'<text x="{ml+x_w(val)+8:.1f}" y="{yy+15.5}" fill="{col}" font-size="12.5" font-weight="800">{fmt_id(val)}%</text>')

    # Exposure gap annotation (34.13% -> 52.23% = 18.1 pp phone-only)
    x_int = ml + x_w(34.13)
    pill_x = W - 114
    parts.append(f'<line x1="{x_int:.1f}" y1="{y0}" x2="{x_int:.1f}" y2="{y0+3*bh+2*gap}" stroke="#C4482E" stroke-width="1.2" stroke-dasharray="3 3"/>')
    parts.append(f'<rect x="{pill_x:.1f}" y="{y0+34}" width="112" height="38" rx="8" fill="#F8E5DF" stroke="#C4482E" stroke-opacity="0.5"/>')
    parts.append(f'<text x="{pill_x+56:.1f}" y="{y0+50}" text-anchor="middle" fill="#A2341E" font-size="11.5" font-weight="900">+18,1 poin</text>')
    parts.append(f'<text x="{pill_x+56:.1f}" y="{y0+64}" text-anchor="middle" fill="#7D2A19" font-size="9.2" font-weight="700">HP tanpa internet</text>')

    # Bottom Wealth Disparity Box (65.99% vs 18.03% = 3.7x)
    by = 122
    parts.append(f'<rect x="0" y="{by}" width="{W}" height="82" rx="10" fill="#EFE9DC" stroke="#DCD3C1"/>')
    parts.append(f'<text x="14" y="{by+18}" fill="#374458" font-size="10.5" font-weight="800" letter-spacing="0.04em">AKSES INTERNET LANSIA MENURUT PENGELUARAN RUMAH TANGGA</text>')

    # Two comparison bars on left, 3.7x badge on right
    w_ml = 96
    w_pw = 240
    # 20% terkaya
    parts.append(f'<text x="{w_ml-8}" y="{by+43}" text-anchor="end" fill="#0F213B" font-size="11.5" font-weight="700">20% terkaya</text>')
    parts.append(f'<rect x="{w_ml}" y="{by+30}" width="{w_pw}" height="17" rx="4" fill="#DDD5C5"/>')
    parts.append(f'<rect x="{w_ml}" y="{by+30}" width="{w_pw*0.6599:.1f}" height="17" rx="4" fill="#0F213B"/>')
    parts.append(f'<text x="{w_ml+w_pw*0.6599+7:.1f}" y="{by+43}" fill="#0F213B" font-size="12" font-weight="800">65,99%</text>')

    # 40% termiskin
    parts.append(f'<text x="{w_ml-8}" y="{by+68}" text-anchor="end" fill="#5A6678" font-size="11.5" font-weight="700">40% termiskin</text>')
    parts.append(f'<rect x="{w_ml}" y="{by+55}" width="{w_pw}" height="17" rx="4" fill="#DDD5C5"/>')
    parts.append(f'<rect x="{w_ml}" y="{by+55}" width="{w_pw*0.1803:.1f}" height="17" rx="4" fill="#7D8899"/>')
    parts.append(f'<text x="{w_ml+w_pw*0.1803+7:.1f}" y="{by+68}" fill="#4A5568" font-size="12" font-weight="800">18,03%</text>')

    # 3.7x callout pill
    parts.append(f'<rect x="{W-96}" y="{by+28}" width="84" height="45" rx="9" fill="#C4482E"/>')
    parts.append(f'<text x="{W-54}" y="{by+52}" text-anchor="middle" fill="#FDFBF6" font-size="21" font-weight="900">3,7×</text>')
    parts.append(f'<text x="{W-54}" y="{by+66}" text-anchor="middle" fill="#FCE5DE" font-size="9.2" font-weight="700">lebih tinggi</text>')

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  {''.join(parts)}
</svg>"""


# ---------------------------------------------------------------------------
# 5. Chart P1 (Left): Real Monthly Google Trends SVG (2021-2026)
# ---------------------------------------------------------------------------
def build_chart_p1_trends() -> str:
    df = pd.read_csv(DATA_RAW / "google_trends" / "trends_ai_scam_terms_monthly.csv")
    df = df[df["isPartial"] == False].reset_index(drop=True)  # Exclude partial Dec 2026
    n = len(df)
    W, H = 315, 138
    ml, mr, mt, mb = 26, 12, 22, 22
    pw, ph = W - ml - mr, H - mt - mb

    def x_pos(i):
        return ml + (i / (n - 1)) * pw

    def y_pos(v):
        return mt + ph * (1.0 - v / 105.0)

    vid_pts = [f"{x_pos(i):.1f},{y_pos(v):.1f}" for i, v in enumerate(df["video AI"])]
    sua_pts = [f"{x_pos(i):.1f},{y_pos(v):.1f}" for i, v in enumerate(df["suara AI"])]
    vid_area = f"{x_pos(0):.1f},{y_pos(0):.1f} " + " ".join(vid_pts) + f" {x_pos(n-1):.1f},{y_pos(0):.1f}"

    # Find changepoint indices (2023-12-01 and 2024-04-01)
    idx_dec23 = df.index[df["date"] == "2023-12-01"][0]
    idx_apr24 = df.index[df["date"] == "2024-04-01"][0]
    x_d23 = x_pos(idx_dec23)
    x_a24 = x_pos(idx_apr24)

    # Year ticks
    yr_ticks = []
    for yr in ["2021", "2022", "2023", "2024", "2025", "2026"]:
        matches = df.index[df["date"] == f"{yr}-01-01"].tolist()
        if matches:
            xx = x_pos(matches[0])
            yr_ticks.append(f'<text x="{xx:.1f}" y="{H-5}" text-anchor="middle" fill="#5A6678" font-size="9.5" font-weight="600">{yr}</text>')

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  <!-- Grid -->
  <line x1="{ml}" y1="{y_pos(0):.1f}" x2="{W-mr}" y2="{y_pos(0):.1f}" stroke="#0F213B" stroke-width="1"/>
  <line x1="{ml}" y1="{y_pos(50):.1f}" x2="{W-mr}" y2="{y_pos(50):.1f}" stroke="#DED7C8" stroke-dasharray="3 3" stroke-width="0.9"/>
  <line x1="{ml}" y1="{y_pos(100):.1f}" x2="{W-mr}" y2="{y_pos(100):.1f}" stroke="#DED7C8" stroke-dasharray="3 3" stroke-width="0.9"/>
  <text x="{ml-5}" y="{y_pos(100)+3:.1f}" text-anchor="end" fill="#5A6678" font-size="9">100</text>
  <text x="{ml-5}" y="{y_pos(50)+3:.1f}" text-anchor="end" fill="#5A6678" font-size="9">50</text>
  <text x="{ml-5}" y="{y_pos(0)+3:.1f}" text-anchor="end" fill="#5A6678" font-size="9">0</text>

  <!-- Area & Lines -->
  <polygon points="{vid_area}" fill="#C4482E" opacity="0.14"/>
  <polyline points="{' '.join(vid_pts)}" fill="none" stroke="#C4482E" stroke-width="2.2" stroke-linejoin="round"/>
  <polyline points="{' '.join(sua_pts)}" fill="none" stroke="#C98A2B" stroke-width="2.0" stroke-linejoin="round"/>

  <!-- Changepoint markers -->
  <line x1="{x_d23:.1f}" y1="{mt-4}" x2="{x_d23:.1f}" y2="{y_pos(0):.1f}" stroke="#A2341E" stroke-width="1.2" stroke-dasharray="3 2"/>
  <rect x="{x_d23-58:.1f}" y="{mt+18}" width="54" height="16" rx="4" fill="#F8E5DF" stroke="#C4482E" stroke-opacity="0.45"/>
  <text x="{x_d23-31:.1f}" y="{mt+29}" text-anchor="middle" fill="#A2341E" font-size="8.6" font-weight="800">Des 2023</text>

  <line x1="{x_a24:.1f}" y1="{mt+10}" x2="{x_a24:.1f}" y2="{y_pos(0):.1f}" stroke="#B07419" stroke-width="1.1" stroke-dasharray="2 2"/>
  <rect x="{x_a24+3:.1f}" y="{mt+3}" width="50" height="15" rx="4" fill="#F6ECD9"/>
  <text x="{x_a24+28:.1f}" y="{mt+13.5}" text-anchor="middle" fill="#9A6312" font-size="8.4" font-weight="800">Apr 2024</text>

  <!-- Inline legend cleanly in open upper-left space -->
  <line x1="{ml+4}" y1="10" x2="{ml+17}" y2="10" stroke="#C4482E" stroke-width="2.4"/>
  <text x="{ml+21}" y="13" fill="#A2341E" font-size="9.5" font-weight="800">"video AI"</text>
  <line x1="{ml+80}" y1="10" x2="{ml+93}" y2="10" stroke="#C98A2B" stroke-width="2.2"/>
  <text x="{ml+97}" y="13" fill="#9A6312" font-size="9.5" font-weight="800">"suara AI"</text>

  {''.join(yr_ticks)}
</svg>"""


# ---------------------------------------------------------------------------
# 6. Chart P2: REAL 38-Province Indonesia Choropleth SVG Map + Top-8 Pins
# ---------------------------------------------------------------------------
def build_indonesia_map_svg():
    df = pd.read_csv(DATA_PROC / "provinsi_2025_master_ikdl.csv")
    gdf = gpd.read_file(DATA_RAW / "geo" / "provinsi_38.geojson")

    # Normalize the 2 province names so 38/38 match cleanly
    name_map = {
        "Daerah Istimewa Yogyakarta": "DI Yogyakarta",
        "Kepulauan Bangka Belitung": "Kep. Bangka Belitung",
    }
    gdf["prov_key"] = gdf["PROVINSI"].replace(name_map)
    gdf = gdf.merge(df, left_on="prov_key", right_on="provinsi", how="left")
    assert gdf["IKDL"].isna().sum() == 0, "Unmatched province in GeoJSON!"

    # Simplify geometry slightly for razor-sharp, fast vector rendering
    gdf["geometry"] = gdf["geometry"].simplify(0.05, preserve_topology=True)

    # Projection box: lon [94.8, 141.3], lat [-11.3, 6.3]
    W, H = 560, 224
    lon_min, lon_max = 94.7, 141.4
    lat_min, lat_max = -11.3, 6.4

    def proj(lon, lat):
        x = 10 + (lon - lon_min) / (lon_max - lon_min) * (W - 20)
        y = 10 + (lat_max - lat) / (lat_max - lat_min) * (H - 44)
        return x, y

    # 5-step editorial warm terracotta choropleth ramp
    def ikdl_color(val, rank):
        if rank <= 8:
            if val >= 0.55:
                return "#8F1D14"
            return "#C4482E"
        if val >= 0.47:
            return "#DF8663"
        if val >= 0.42:
            return "#EBB99A"
        if val >= 0.35:
            return "#E5D5BF"
        return "#DDD7C9"

    def geom_to_path(geom):
        polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
        segs = []
        for poly in polys:
            coords = list(poly.exterior.coords)
            if len(coords) < 4:
                continue
            pts = [f"{proj(x,y)[0]:.1f},{proj(x,y)[1]:.1f}" for x, y in coords]
            segs.append("M" + "L".join(pts) + "Z")
        return " ".join(segs)

    paths = []
    for _, row in gdf.iterrows():
        d_str = geom_to_path(row["geometry"])
        if not d_str:
            continue
        col = ikdl_color(float(row["IKDL"]), int(row["rank"]))
        sw = 0.9 if row["rank"] <= 8 else 0.55
        sc = "#FDFBF6" if row["rank"] <= 8 else "#F6F2E9"
        paths.append(f'<path d="{d_str}" fill="{col}" stroke="{sc}" stroke-width="{sw}"/>')

    # Clean, manually tuned non-overlapping callout pins for the 8 stable provinces
    # Format: (rank, target_lon, target_lat, pin_dx, pin_dy, is_t3)
    pins_spec = [
        (1, 110.42, -7.88, -14, 18, True),   # DI Yogyakarta (south of Java, clear above legend)
        (2, 104.55,  1.05,  -2, -24, False), # Kepulauan Riau (north of Batam/Bintan)
        (3, 115.45, -2.85,  14, 21, True),   # Kalimantan Selatan (southeast Borneo)
        (4, 116.50,  0.50,  22, -16, False), # Kalimantan Timur (east Borneo)
        (5, 122.10, -4.05,  22, 12, False),  # Sulawesi Tenggara (SE Sulawesi)
        (6, 100.40, -0.80, -24, 14, False),  # Sumatera Barat (west of Sumatra)
        (7, 117.15, -8.65,  14, -18, True),  # Nusa Tenggara Barat (north-east in Flores Sea, clear of Pin 3 & legend!)
        (8, 113.40, -1.55, -24, -18, False), # Kalimantan Tengah (west-central Borneo)
    ]

    pin_svg = []
    for rk, lon, lat, dx, dy, is_t3 in pins_spec:
        tx, ty = proj(lon, lat)
        px, py = tx + dx, ty + dy
        fill = "#A2341E" if is_t3 else "#0F213B"
        pin_svg.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{fill}" stroke-width="1.3"/>')
        pin_svg.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.6" fill="#FDFBF6" stroke="{fill}" stroke-width="1.4"/>')
        pin_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9.5" fill="{fill}" stroke="#FDFBF6" stroke-width="1.6"/>')
        pin_svg.append(f'<text x="{px:.1f}" y="{py+3.7:.1f}" text-anchor="middle" fill="#FDFBF6" font-size="10.5" font-weight="900">{rk}</text>')

    # Legend bar cleanly separated along bottom strip
    legend = """
    <line x1="12" y1="196" x2="548" y2="196" stroke="#DDD5C5" stroke-width="1"/>
    <g transform="translate(12, 204)">
      <text x="0" y="9" fill="#4A5568" font-size="9.2" font-weight="700">Indeks IKDL:</text>
      <rect x="64" y="0" width="16" height="10" rx="2" fill="#DDD7C9"/><text x="83" y="9" fill="#5A6678" font-size="8.6">Rendah</text>
      <rect x="120" y="0" width="16" height="10" rx="2" fill="#EBB99A"/>
      <rect x="138" y="0" width="16" height="10" rx="2" fill="#DF8663"/>
      <rect x="156" y="0" width="16" height="10" rx="2" fill="#C4482E"/>
      <rect x="174" y="0" width="16" height="10" rx="2" fill="#8F1D14"/><text x="194" y="9" fill="#8F1D14" font-size="8.6" font-weight="800">Tinggi (0,60)</text>

      <circle cx="290" cy="5" r="5" fill="#A2341E"/><text x="299" y="9" fill="#A2341E" font-size="8.8" font-weight="800">Kerentanan tinggi (T3)</text>
      <circle cx="422" cy="5" r="5" fill="#0F213B"/><text x="431" y="9" fill="#0F213B" font-size="8.8" font-weight="800">Paparan tinggi (T2)</text>
    </g>"""

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  <rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="#F2EDE1" stroke="#E0D8C8"/>
  {''.join(paths)}
  {''.join(pin_svg)}
  {legend}
</svg>"""


# ---------------------------------------------------------------------------
# 7. Chart P3: Generational Column Chart (APJII 2026) - Zero-Baseline Honest!
# ---------------------------------------------------------------------------
def build_chart_p3() -> str:
    data = [
        ("Gen Z", 23.2, False),
        ("Milenial", 23.6, False),
        ("Gen X", 24.7, False),
        ("Boomer", 26.1, True),
        ("Pre-\nBoomer", 28.9, True),
    ]
    W, H = 310, 268
    ml, mr, mt, mb = 32, 12, 34, 40
    pw, ph = W - ml - mr, H - mt - mb
    ymax = 35.0

    def y_pos(v):
        return mt + ph * (1.0 - v / ymax)

    parts = []
    # Grid lines starting honestly from 0%
    for tick in [0, 10, 20, 30]:
        yy = y_pos(tick)
        sw = 1.2 if tick == 0 else 0.9
        sc = "#0F213B" if tick == 0 else "#DED7C8"
        dash = "" if tick == 0 else 'stroke-dasharray="3 3"'
        parts.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{W-mr}" y2="{yy:.1f}" stroke="{sc}" stroke-width="{sw}" {dash}/>')
        parts.append(f'<text x="{ml-6}" y="{yy+3.5:.1f}" text-anchor="end" fill="#5A6678" font-size="10" font-weight="600">{tick}%</text>')

    col_w = pw / len(data)
    bw = col_w * 0.62
    centers = []
    for i, (lbl, val, hi) in enumerate(data):
        cx = ml + i * col_w + col_w / 2.0
        bx = cx - bw / 2.0
        by = y_pos(val)
        bh = y_pos(0) - by
        col = "#C4482E" if hi else "#A7B0BC"
        centers.append((cx, by))

        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="{col}"/>')
        parts.append(f'<text x="{cx:.1f}" y="{by-8:.1f}" text-anchor="middle" fill="{"#A2341E" if hi else "#374458"}" font-size="12" font-weight="{"900" if hi else "700"}">{fmt_id(val,1)}%</text>')

        lines = lbl.split("\n")
        for li, ln in enumerate(lines):
            parts.append(f'<text x="{cx:.1f}" y="{y_pos(0)+16+li*13:.1f}" text-anchor="middle" fill="{"#A2341E" if hi else "#374458"}" font-size="10.8" font-weight="{"800" if hi else "700"}">{ln}</text>')

    # Subtle ascending guide arrow showing +5.7 poin gradient
    x0, y0 = centers[0][0], centers[0][1] - 26
    x4, y4 = centers[4][0], centers[4][1] - 26
    parts.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x4-6:.1f}" y2="{y4+2:.1f}" stroke="#C4482E" stroke-width="1.6" stroke-dasharray="4 3"/>')
    parts.append(f'<polygon points="{x4:.1f},{y4:.1f} {x4-10:.1f},{y4-2:.1f} {x4-7:.1f},{y4+6:.1f}" fill="#C4482E"/>')
    mx, my = (x0 + x4) / 2.0 - 12, (y0 + y4) / 2.0 - 10
    parts.append(f'<rect x="{mx-36:.1f}" y="{my-11:.1f}" width="72" height="18" rx="9" fill="#F8E5DF" stroke="#C4482E" stroke-width="0.9"/>')
    parts.append(f'<text x="{mx:.1f}" y="{my+1.5:.1f}" text-anchor="middle" fill="#A2341E" font-size="10" font-weight="800">+5,7 poin</text>')

    return f"""<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Avenir Next, Helvetica Neue, sans-serif">
  {''.join(parts)}
</svg>"""


# ---------------------------------------------------------------------------
# 8. Build Complete A3 Editorial HTML Poster (1754 x 2481 logical px)
# ---------------------------------------------------------------------------
def build_html() -> str:
    hero_svg = build_hero_illustration_svg()
    chart_l1 = build_chart_l1()
    chart_l2 = build_chart_l2()
    chart_l3 = build_chart_l3()
    chart_p1_gt = build_chart_p1_trends()
    map_p2 = build_indonesia_map_svg()
    chart_p3 = build_chart_p3()

    # Load exact top-8 rows from CSV for the P2 paired matrix
    df_ikdl = pd.read_csv(DATA_PROC / "provinsi_2025_master_ikdl.csv").head(8)
    t3_set = {"DI Yogyakarta", "Kalimantan Selatan", "Nusa Tenggara Barat"}
    top8_html = []
    for _, r in df_ikdl.iterrows():
        rk = int(r["rank"])
        prov = r["provinsi"]
        val = float(r["IKDL"])
        pct = (val / 0.6001) * 100.0
        is_t3 = prov in t3_set
        col = "#C4482E" if is_t3 else "#0F213B"
        badge_bg = "#A2341E" if is_t3 else "#0F213B"
        top8_html.append(f"""
        <div class="p2-row">
          <span class="p2-rank" style="background:{badge_bg}">{rk}</span>
          <span class="p2-name">{prov}</span>
          <div class="p2-bar-bg"><div class="p2-bar-fill" style="width:{pct:.1f}%;background:{col}"></div></div>
          <span class="p2-val" style="color:{col}">{fmt_id(val, 2)}</span>
        </div>""")

    html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>KIS ANAVA #21 — Mereka Tidak Tertinggal, Kita yang Terlambat Melindungi</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1754px;
    height: 2481px;
    overflow: hidden;
    background: #F6F2E9;
    color: #0F213B;
    font-family: 'Avenir Next', -apple-system, 'Helvetica Neue', sans-serif;
    font-variant-numeric: tabular-nums;
    -webkit-font-smoothing: antialiased;
  }}

  .poster {{
    width: 1754px;
    height: 2481px;
    padding: 44px 52px 34px;
    display: flex;
    flex-direction: column;
    gap: 20px;
    background: #F6F2E9;
    position: relative;
  }}

  /* Subtle top & bottom publication trim bars */
  .poster::before {{
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 10px;
    background: linear-gradient(90deg, #0F213B 0%, #0F213B 58%, #C4482E 58%, #C4482E 82%, #0E6359 82%, #0E6359 100%);
  }}

  .serif {{ font-family: 'Charter', 'Georgia', serif; }}

  /* ==================== ZONE 1: HEADER ==================== */
  .header-zone {{
    flex: none;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .eyebrow-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 10px;
    border-bottom: 1.5px solid #D5CCB8;
  }}
  .eyebrow-left {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .tag-navy {{
    background: #0F213B;
    color: #F6F2E9;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 0.09em;
    padding: 5px 12px;
    border-radius: 5px;
    text-transform: uppercase;
  }}
  .eyebrow-text {{
    font-size: 15px;
    font-weight: 600;
    color: #374458;
    letter-spacing: 0.01em;
  }}
  .team-badge {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 14px;
    font-weight: 800;
    color: #0F213B;
    border: 2px solid #0F213B;
    border-radius: 7px;
    padding: 4px 14px;
    background: #FDFBF6;
    letter-spacing: 0.04em;
  }}
  .team-badge span.dot {{
    width: 7px; height: 7px; border-radius: 50%; background: #C4482E; display: inline-block;
  }}

  .hero-split {{
    display: grid;
    grid-template-columns: 1.85fr 1fr;
    gap: 28px;
    align-items: stretch;
  }}
  .hero-left {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 12px;
  }}
  .hero-title {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 62px;
    line-height: 1.06;
    letter-spacing: -0.02em;
    color: #0F213B;
    font-weight: 400;
  }}
  .hero-title strong {{
    font-weight: 900;
    display: block;
    margin-top: 3px;
  }}
  .hero-title .accent {{
    color: #C4482E;
  }}
  .hero-sub {{
    font-size: 24px;
    line-height: 1.32;
    font-weight: 600;
    color: #374458;
  }}

  .hero-hook-strip {{
    background: #0F213B;
    color: #F6F2E9;
    border-radius: 14px;
    padding: 16px 24px;
    display: flex;
    align-items: center;
    gap: 24px;
  }}
  .hook-num {{
    font-size: 46px;
    font-weight: 900;
    line-height: 1;
    letter-spacing: -0.02em;
    white-space: nowrap;
    flex: none;
  }}
  .hook-num .arrow {{ color: #E87D64; margin: 0 4px; }}
  .hook-num .end {{ color: #F28B72; }}
  .hook-divider {{
    width: 2px;
    height: 46px;
    background: rgba(246, 242, 233, 0.25);
    flex: none;
  }}
  .hook-copy {{
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}
  .hook-copy p {{
    font-size: 18px;
    line-height: 1.3;
    font-weight: 600;
    color: #F6F2E9;
  }}
  .hook-copy span {{
    font-size: 12.5px;
    color: #B6C2D4;
    font-weight: 600;
  }}

  .hero-art {{
    height: 310px;
    border-radius: 18px;
    overflow: hidden;
  }}

  /* ==================== SECTION HEADERS ==================== */
  .zone {{
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}
  .zone-head {{
    display: flex;
    align-items: center;
    gap: 14px;
    border-top: 2.5px solid #0F213B;
    padding-top: 10px;
  }}
  .zone-pill {{
    font-size: 12.5px;
    font-weight: 800;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    padding: 4px 11px;
    border-radius: 5px;
    color: #FDFBF6;
    flex: none;
  }}
  .zone-pill.latar {{ background: #0F213B; }}
  .zone-pill.bahas {{ background: #C4482E; }}
  .zone-pill.solusi {{ background: #0E6359; }}
  .zone-bridge {{
    font-size: 15px;
    font-weight: 600;
    color: #4A5668;
  }}

  /* ==================== CARDS ==================== */
  .card {{
    background: #FDFBF6;
    border: 1.5px solid #DFD7C6;
    border-radius: 14px;
    padding: 18px 20px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    min-width: 0;
  }}
  .card-title {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 23px;
    line-height: 1.18;
    font-weight: 800;
    color: #0F213B;
    letter-spacing: -0.01em;
  }}
  .card-copy {{
    font-size: 15.2px;
    line-height: 1.44;
    color: #2C394B;
    font-weight: 500;
  }}
  .card-foot {{
    font-size: 11.5px;
    line-height: 1.32;
    color: #5C6879;
    font-weight: 600;
    border-top: 1px solid #EAE3D5;
    padding-top: 7px;
  }}

  /* ==================== ZONE 2: LATAR BELAKANG ==================== */
  .latar-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
  }}
  .latar-grid .card {{
    height: 416px;
  }}
  .chart-wrap {{
    flex: 1;
    display: flex;
    align-items: center;
  }}

  /* ==================== ZONE 3: PEMBAHASAN ==================== */
  .bahas-grid {{
    display: grid;
    grid-template-columns: 1.34fr 1.28fr 0.72fr;
    gap: 20px;
  }}
  .bahas-grid .card {{
    height: 612px;
  }}

  /* P1 internal flow, modus, and dual strip */
  .p1-flow {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
  }}
  .flow-step {{
    background: #F6ECE6;
    border: 1px solid #EBCFC5;
    border-radius: 9px;
    padding: 9px 10px;
    display: flex;
    flex-direction: column;
    gap: 3px;
  }}
  .flow-step.last {{
    background: #C4482E;
    border-color: #C4482E;
    color: #FDFBF6;
  }}
  .flow-num {{
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.05em;
    color: #A2341E;
    text-transform: uppercase;
  }}
  .flow-step.last .flow-num {{ color: #FAD8CE; }}
  .flow-title {{
    font-size: 14px;
    font-weight: 800;
    color: #0F213B;
  }}
  .flow-step.last .flow-title {{ color: #FDFBF6; }}
  .flow-desc {{
    font-size: 12px;
    line-height: 1.28;
    color: #463936;
    font-weight: 500;
  }}
  .flow-step.last .flow-desc {{ color: #FCEBE6; }}

  .modus-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }}
  .modus-card {{
    border: 1.5px solid #D99B8A;
    background: #FCF6F3;
    border-radius: 10px;
    padding: 9px 12px;
    display: flex;
    flex-direction: column;
    gap: 3px;
  }}
  .modus-tag {{
    font-size: 11px;
    font-weight: 800;
    color: #A2341E;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }}
  .modus-body {{
    font-size: 13px;
    line-height: 1.35;
    color: #2B3647;
    font-weight: 600;
  }}

  .p1-bottom {{
    display: grid;
    grid-template-columns: 1.32fr 1fr;
    gap: 14px;
    align-items: stretch;
  }}
  .p1-subbox {{
    background: #F4EFE3;
    border: 1px solid #E2DACA;
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
  }}
  .subbox-title {{
    font-size: 11px;
    font-weight: 800;
    color: #374458;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }}

  /* Iceberg funnel */
  .funnel {{
    display: flex;
    flex-direction: column;
    gap: 6px;
    flex: 1;
    justify-content: center;
  }}
  .funnel-row {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .funnel-bar {{
    height: 29px;
    border-radius: 6px;
    display: flex;
    align-items: center;
    padding: 0 10px;
    color: #FDFBF6;
    font-size: 13px;
    font-weight: 800;
    white-space: nowrap;
  }}
  .funnel-note {{
    font-size: 11px;
    color: #4A5568;
    font-weight: 600;
    line-height: 1.3;
  }}

  /* P2 top-8 matrix */
  .p2-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 7px 18px;
  }}
  .p2-row {{
    display: grid;
    grid-template-columns: 20px 130px 1fr 34px;
    align-items: center;
    gap: 6px;
    font-size: 12.2px;
  }}
  .p2-rank {{
    width: 19px;
    height: 19px;
    border-radius: 50%;
    color: #FDFBF6;
    font-size: 10.5px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .p2-name {{
    font-weight: 700;
    color: #0F213B;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .p2-bar-bg {{
    height: 9px;
    background: #EAE3D5;
    border-radius: 4px;
    overflow: hidden;
  }}
  .p2-bar-fill {{
    height: 100%;
    border-radius: 4px;
  }}
  .p2-val {{
    font-weight: 800;
    text-align: right;
  }}
  .p2-tip-note {{
    background: #F4EFE3;
    border-left: 4px solid #C4482E;
    border-radius: 0 8px 8px 0;
    padding: 8px 11px;
    font-size: 12px;
    line-height: 1.35;
    color: #2C394B;
    font-weight: 600;
  }}

  /* P3 note box */
  .p3-note {{
    background: #F4EFE3;
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 11.8px;
    line-height: 1.35;
    color: #374458;
    font-weight: 600;
  }}

  /* ==================== ZONE 4: SOLUSI & KESIMPULAN ==================== */
  .solusi-zone {{
    flex: 1;
    min-height: 0;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .solusi-split {{
    display: grid;
    grid-template-columns: 1.44fr 1fr;
    gap: 22px;
    flex: 1;
    min-height: 0;
  }}

  /* S-A: Tactile Saveable Family Card */
  .family-card {{
    background: #0E5E55;
    color: #F6F2E9;
    border-radius: 18px;
    padding: 18px;
    display: flex;
    flex-direction: column;
  }}
  .family-inner {{
    border: 2px dashed rgba(246, 242, 233, 0.38);
    border-radius: 13px;
    padding: 20px 22px 18px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 16px;
    height: 100%;
  }}
  .family-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
  }}
  .family-title {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 34px;
    font-weight: 900;
    line-height: 1.1;
    color: #FDFBF6;
  }}
  .save-pill {{
    background: rgba(246, 242, 233, 0.16);
    border: 1.5px solid rgba(246, 242, 233, 0.55);
    color: #FDFBF6;
    border-radius: 99px;
    padding: 6px 14px;
    font-size: 12.5px;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    white-space: nowrap;
  }}

  .steps-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
  }}
  .step-box {{
    background: rgba(255, 255, 255, 0.11);
    border: 1px solid rgba(246, 242, 233, 0.22);
    border-radius: 12px;
    padding: 17px 16px 16px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  .step-top {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .step-circle {{
    width: 32px;
    height: 32px;
    border-radius: 50%;
    background: #F6F2E9;
    color: #0E5E55;
    font-size: 18px;
    font-weight: 900;
    display: flex;
    align-items: center;
    justify-content: center;
    flex: none;
  }}
  .step-label {{
    font-size: 19px;
    font-weight: 800;
    color: #FDFBF6;
    line-height: 1.15;
  }}
  .step-text {{
    font-size: 16px;
    line-height: 1.44;
    color: #EBF5F3;
    font-weight: 500;
  }}

  .setup-grid {{
    display: grid;
    grid-template-columns: 0.92fr 1.08fr;
    gap: 14px;
  }}
  .setup-box {{
    background: rgba(8, 52, 46, 0.45);
    border: 1.5px solid rgba(246, 242, 233, 0.32);
    border-radius: 12px;
    padding: 16px 17px;
    display: flex;
    gap: 12px;
    align-items: flex-start;
  }}
  .setup-icon {{
    width: 36px;
    height: 36px;
    border-radius: 9px;
    background: rgba(246, 242, 233, 0.15);
    display: flex;
    align-items: center;
    justify-content: center;
    flex: none;
    margin-top: 2px;
  }}
  .setup-body {{
    font-size: 15.6px;
    line-height: 1.44;
    color: #EBF5F3;
    font-weight: 500;
  }}
  .setup-body b {{
    color: #FDFBF6;
    font-weight: 800;
  }}

  .lansia-banner {{
    background: #F6F2E9;
    color: #0F213B;
    border-radius: 13px;
    border-left: 8px solid #C4482E;
    padding: 15px 20px;
    display: flex;
    flex-direction: column;
    gap: 5px;
  }}
  .lansia-kicker {{
    font-size: 11.5px;
    font-weight: 900;
    letter-spacing: 0.08em;
    color: #A2341E;
    text-transform: uppercase;
  }}
  .lansia-quote {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 23px;
    line-height: 1.24;
    font-weight: 900;
    color: #0F213B;
  }}

  /* S-B: Systemic Actors */
  .system-panel {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 12px;
  }}
  .system-head {{
    display: flex;
    flex-direction: column;
    gap: 2px;
  }}
  .system-title {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 29px;
    font-weight: 900;
    color: #0F213B;
    line-height: 1.15;
  }}
  .system-sub {{
    font-size: 14px;
    font-weight: 600;
    color: #5A6678;
  }}
  .actor-list {{
    display: flex;
    flex-direction: column;
    gap: 12px;
    flex: 1;
    justify-content: space-between;
  }}
  .actor-card {{
    background: #FDFBF6;
    border: 1.5px solid #DFD7C6;
    border-left: 6px solid #0F213B;
    border-radius: 12px;
    padding: 14px 16px;
    display: flex;
    gap: 14px;
    align-items: center;
    flex: 1;
  }}
  .actor-icon {{
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex: none;
    margin-top: 2px;
  }}
  .actor-content {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    flex: 1;
  }}
  .actor-name {{
    font-size: 16px;
    font-weight: 800;
    color: #0F213B;
  }}
  .actor-desc {{
    font-size: 14.8px;
    line-height: 1.4;
    color: #2E3B4E;
    font-weight: 500;
  }}
  .mini-gauge {{
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 4px;
  }}
  .mini-gauge-bg {{
    flex: 1;
    height: 8px;
    border-radius: 4px;
    background: #E4DDD0;
    overflow: hidden;
  }}
  .mini-gauge-fill {{
    width: 22.2%;
    height: 100%;
    background: #0E6359;
    border-radius: 4px;
  }}
  .mini-gauge-lbl {{
    font-size: 11px;
    font-weight: 800;
    color: #0E6359;
    white-space: nowrap;
  }}

  /* S-C: Editorial Closing Band */
  .closing-band {{
    background: #0F213B;
    color: #F6F2E9;
    border-radius: 13px;
    padding: 18px 28px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
  }}
  .closing-text {{
    font-family: 'Charter', 'Georgia', serif;
    font-size: 27px;
    line-height: 1.24;
    font-weight: 700;
  }}
  .closing-text .hi {{
    color: #F28B72;
    font-weight: 900;
  }}
  .closing-mark {{
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #B7C4D6;
    border-left: 2px solid rgba(246, 242, 233, 0.25);
    padding-left: 18px;
    white-space: nowrap;
    line-height: 1.4;
  }}

  /* S-D: Footer */
  .footer {{
    display: flex;
    align-items: center;
    gap: 18px;
    border-top: 1.5px solid #C9C0AE;
    padding-top: 12px;
  }}
  .sdg-group {{
    display: flex;
    gap: 7px;
    flex: none;
  }}
  .sdg-pill {{
    width: 56px;
    height: 52px;
    border-radius: 7px;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-weight: 900;
    line-height: 1.08;
  }}
  .sdg-pill .s-top {{ font-size: 9px; letter-spacing: 0.06em; opacity: 0.92; }}
  .sdg-pill .s-num {{ font-size: 20px; }}
  .sdg-10 {{ background: #DD1367; }}
  .sdg-16 {{ background: #00689D; }}
  .sdg-4  {{ background: #C5192D; }}

  .footer-sources {{
    flex: 1;
    font-size: 11.4px;
    line-height: 1.42;
    color: #3E4A5C;
    font-weight: 500;
  }}
  .footer-sources b {{
    color: #0F213B;
    font-weight: 800;
  }}
  .footer-id {{
    flex: none;
    text-align: right;
    display: flex;
    flex-direction: column;
    gap: 2px;
  }}
  .footer-id .tid {{
    font-size: 14px;
    font-weight: 900;
    color: #0F213B;
  }}
  .footer-id .evt {{
    font-size: 11px;
    font-weight: 700;
    color: #5A6678;
    letter-spacing: 0.04em;
  }}
</style>
</head>
<body>
<div class="poster">

  <!-- ==================== ZONE 1: HEADER (15%) ==================== -->
  <header class="header-zone">
    <div class="eyebrow-bar">
      <div class="eyebrow-left">
        <span class="tag-navy">Transformasi Digital</span>
        <span class="eyebrow-text">Indonesia dalam Data · Menuju Pembangunan Digital yang Inklusif</span>
      </div>
      <div class="team-badge"><span class="dot"></span><span>KIS ANAVA #21 · [NOMOR TIM]</span></div>
    </div>

    <div class="hero-split">
      <div class="hero-left">
        <h1 class="hero-title">
          Mereka Tidak Tertinggal,
          <strong>Kita yang <span class="accent">Terlambat Melindungi</span></strong>
        </h1>
        <p class="hero-sub">Menjaga lansia dari penipuan video dan suara palsu buatan AI</p>
        <div class="hero-hook-strip">
          <div class="hook-num">14,10%<span class="arrow">→</span><span class="end">34,13%</span></div>
          <div class="hook-divider"></div>
          <div class="hook-copy">
            <p>Begitu cepat lansia 60+ mengakses internet dari 2021 ke 2025.</p>
            <span>BPS, Statistik Penduduk Lanjut Usia 2021–2025 (Susenas)</span>
          </div>
        </div>
      </div>

      <div class="hero-art">
        {hero_svg}
      </div>
    </div>
  </header>

  <!-- ==================== ZONE 2: LATAR BELAKANG (20%) ==================== -->
  <section class="zone">
    <div class="zone-head">
      <span class="zone-pill latar">01 · Latar Belakang</span>
      <span class="zone-bridge">Lansia sudah masuk ke dunia digital, sementara pemahaman risiko dan perlindungan belum menyusul.</span>
    </div>

    <div class="latar-grid">
      <!-- L1 -->
      <article class="card">
        <div>
          <h2 class="card-title">Mereka mengejar, makin cepat</h2>
          <p class="card-copy" style="margin-top:7px">Ini bukan kebetulan setahun. Pada 2021, satu dari tujuh lansia mengakses internet. Pada 2025, sudah satu dari tiga. Setahun terakhir (2024–2025) naik 7,71 poin. Tren ini naik di 30 dari 32 provinsi.</p>
        </div>
        <div class="chart-wrap">{chart_l1}</div>
        <div class="card-foot">Uji Mann–Kendall (p = 0,027; 30/32 provinsi naik signifikan) · BPS 2021–2025.</div>
      </article>

      <!-- L2 -->
      <article class="card">
        <div>
          <h2 class="card-title">Rekening ada, pemahaman belum</h2>
          <p class="card-copy" style="margin-top:7px">Di usia 51–79 tahun, sembilan dari sepuluh orang (90,51%) sudah memakai layanan keuangan. Tapi yang benar-benar paham cara kerjanya baru enam (60,01%). Selisih 30,5 poin ini hampir dua kali lipat kelompok 26–35 tahun (17,6 poin).</p>
        </div>
        <div class="chart-wrap">{chart_l2}</div>
        <div class="card-foot">SNLIK 2026 (OJK–LPS–BPS, n = 75.000) · Catatan: rentang umur survei 51–79, bukan 60+.</div>
      </article>

      <!-- L3 -->
      <article class="card">
        <div>
          <h2 class="card-title">Cukup lewat telepon biasa</h2>
          <p class="card-copy" style="margin-top:7px">Penipu tidak menunggu lansia paham internet. Suara tiruan anak atau cucu bisa masuk lewat telepon biasa. Ada 52,23% lansia memakai HP, padahal yang mengakses internet baru 34,13%. Di 20% rumah tangga terkaya (65,99%), aksesnya 3,7 kali lipat 40% termiskin (18,03%).</p>
        </div>
        <div class="chart-wrap">{chart_l3}</div>
        <div class="card-foot">BPS, Statistik Penduduk Lanjut Usia 2025, Tabel 3.4 dan 6.3.</div>
      </article>
    </div>
  </section>

  <!-- ==================== ZONE 3: PEMBAHASAN (28%) ==================== -->
  <section class="zone">
    <div class="zone-head">
      <span class="zone-pill bahas">02 · Pembahasan</span>
      <span class="zone-bridge">Anatomi jebakan AI, peta 38 provinsi yang paling rawan, dan suara lansia sendiri.</span>
    </div>

    <div class="bahas-grid">
      <!-- P1 -->
      <article class="card">
        <div>
          <h2 class="card-title">Wajah dan suara bisa dipalsukan</h2>
          <p class="card-copy" style="margin-top:6px">Pencarian "video AI" melonjak sejak Desember 2023, lalu "suara AI" April 2024. IASC OJK menerima lebih dari 1.000 laporan penipuan per hari, tapi baru 1.379 terindikasi AI sampai Juni 2026. Hanya 3% korban melapor; angka ini batas bawah.</p>
        </div>

        <div class="p1-flow">
          <div class="flow-step">
            <span class="flow-num">Tahap 1</span>
            <span class="flow-title">Ambil</span>
            <span class="flow-desc">Wajah atau suara dari medsos</span>
          </div>
          <div class="flow-step">
            <span class="flow-num">Tahap 2</span>
            <span class="flow-title">Kirim</span>
            <span class="flow-desc">Lewat WhatsApp atau iklan</span>
          </div>
          <div class="flow-step">
            <span class="flow-num">Tahap 3</span>
            <span class="flow-title">Tekan</span>
            <span class="flow-desc">Bikin panik atau iming-iming</span>
          </div>
          <div class="flow-step last">
            <span class="flow-num">Tahap 4</span>
            <span class="flow-title">Transfer</span>
            <span class="flow-desc">Uang hilang dalam hitungan menit</span>
          </div>
        </div>

        <div class="modus-grid">
          <div class="modus-card">
            <span class="modus-tag">Modus A · Tokoh publik palsu</span>
            <span class="modus-body">Investasi dengan deepfake tokoh publik. Modus AI terbanyak menurut OJK†.</span>
          </div>
          <div class="modus-card">
            <span class="modus-tag">Modus B · Suara keluarga panik</span>
            <span class="modus-body">Meniru suara anak atau cucu untuk meminta transfer darurat.</span>
          </div>
        </div>

        <div class="p1-bottom">
          <div class="p1-subbox">
            <span class="subbox-title">Indeks Google Trends (2021–2026)</span>
            {chart_p1_gt}
          </div>
          <div class="p1-subbox">
            <span class="subbox-title">Gunung es (GASA 2026†)</span>
            <div class="funnel">
              <div class="funnel-row">
                <div class="funnel-bar" style="width:100%;background:#0F213B">70% sasaran</div>
              </div>
              <div class="funnel-row">
                <div class="funnel-bar" style="width:66%;background:#0E6359">10% rugi uang</div>
              </div>
              <div class="funnel-row">
                <div class="funnel-bar" style="width:46%;background:#C4482E">3% melapor</div>
              </div>
            </div>
            <div class="funnel-note">Survei 1.160 responden. Angka resmi IASC baru mencerminkan puncak kecilnya.</div>
          </div>
        </div>

        <div class="card-foot">Uji titik perubahan Pettitt & MK Hamed–Rao (Google Trends 2021–2026) · IASC OJK† · GASA 2026†.</div>
      </article>

      <!-- P2 -->
      <article class="card">
        <div>
          <h2 class="card-title">Provinsi mana yang paling rawan</h2>
          <p class="card-copy" style="margin-top:6px">Risiko lansia tidak sama di tiap provinsi. Saat kami menggabungkan paparan (internet, HP, rekening) dan kerentanan (pendidikan, tinggal sendiri, kemiskinan), 8 provinsi bertahan di 10 besar pada 90% dari 5.000 simulasi. Polanya tidak mengelompok per pulau, jadi perlindungan perlu menyasar per provinsi.</p>
        </div>

        <div>{map_p2}</div>

        <div class="p2-grid">
          {''.join(top8_html)}
        </div>

        <div class="p2-tip-note">
          Tiga provinsi bertanda terakota (DIY, Kalsel, NTB) masuk tipologi kerentanan tinggi (rata-rata lansia tinggal sendiri 7,8%). Autokorelasi spasial lemah (Moran's I = 0,10; p = 0,07).
        </div>

        <div class="card-foot">Indeks = √(paparan × kerentanan) · Simulasi Monte Carlo 5.000× · K-Means k = 3 · BPS Susenas 2025.</div>
      </article>

      <!-- P3 -->
      <article class="card">
        <div>
          <h2 class="card-title">Mereka sendiri minta dilindungi</h2>
          <p class="card-copy" style="margin-top:6px">Lansia tahu apa yang mereka butuhkan. Soal fitur keamanan terpenting, generasi yang lebih tua cenderung memilih fitur anti-penipuan: 23,2% pada Gen Z dan 28,9% pada generasi tertua.</p>
        </div>

        <div class="chart-wrap">{chart_p3}</div>

        <div class="p3-note">
          Persentase responden yang memilih fitur anti-penipuan sebagai yang terpenting. Uji tren Cochran–Armitage (p = 0,08): kecenderungan naik, belum signifikan pada 5%.
        </div>

        <div class="card-foot">APJII, Survei Penetrasi Internet 2026.</div>
      </article>
    </div>
  </section>

  <!-- ==================== ZONE 4: SOLUSI & KESIMPULAN (37%) ==================== -->
  <section class="solusi-zone">
    <div class="zone-head">
      <span class="zone-pill solusi">03 · Solusi dan Kesimpulan</span>
      <span class="zone-bridge">Perlindungan paling dekat dimulai dari rumah, lalu diperkuat komunitas, perbankan, platform, dan negara.</span>
    </div>

    <div class="solusi-split">
      <!-- S-A: Kartu Keluarga -->
      <div class="family-card">
        <div class="family-inner">
          <div class="family-head">
            <h2 class="family-title">Kartu keluarga</h2>
            <span class="save-pill">Simpan, lalu kirim ke grup keluarga</span>
          </div>

          <div class="steps-grid">
            <div class="step-box">
              <div class="step-top">
                <span class="step-circle">1</span>
                <span class="step-label">Stop dulu.</span>
              </div>
              <p class="step-text">Ada telepon atau video keluarga minta uang? Tahan lima menit, jangan langsung transfer.</p>
            </div>
            <div class="step-box">
              <div class="step-top">
                <span class="step-circle">2</span>
                <span class="step-label">Telepon balik.</span>
              </div>
              <p class="step-text">Tutup panggilan itu, hubungi nomor asli di kontak.</p>
            </div>
            <div class="step-box">
              <div class="step-top">
                <span class="step-circle">3</span>
                <span class="step-label">Tanya keluarga lain.</span>
              </div>
              <p class="step-text">Pastikan kabar itu ke anak atau saudara.</p>
            </div>
          </div>

          <div class="setup-grid">
            <div class="setup-box">
              <div class="setup-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#F6F2E9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="15" r="4"/><path d="M10.85 12.15L19 4"/><path d="M18 5l2 2"/><path d="M15 8l2 2"/></svg>
              </div>
              <p class="setup-body"><b>Kata sandi keluarga:</b> sepakati satu kata yang hanya keluarga tahu, tanyakan saat ada telepon darurat.</p>
            </div>
            <div class="setup-box">
              <div class="setup-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#F6F2E9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>
              </div>
              <p class="setup-body"><b>Setelan HP aman:</b> matikan unduh otomatis WhatsApp dari nomor asing, aktifkan pemblokir spam, dan pasang batas transfer harian.</p>
            </div>
          </div>

          <div class="lansia-banner">
            <span class="lansia-kicker">Pesan untuk lansia · Baca dan ingat</span>
            <p class="lansia-quote">Ada yang minta uang lewat telepon atau video? Tutup dulu, lalu telepon anak atau cucu.</p>
          </div>
        </div>
      </div>

      <!-- S-B: Peran Sistem -->
      <div class="system-panel">
        <div class="system-head">
          <h2 class="system-title">Keluarga tidak bisa sendirian</h2>
          <p class="system-sub">Empat lapis dukungan sistem untuk mengejar laju adopsi digital lansia</p>
        </div>

        <div class="actor-list">
          <div class="actor-card" style="border-left-color:#C4482E">
            <div class="actor-icon" style="background:#F8E5DF">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#A2341E" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
            </div>
            <div class="actor-content">
              <span class="actor-name">Posyandu Lansia &amp; PKK</span>
              <p class="actor-desc">Gelar simulasi 10–15 menit di 8 provinsi prioritas, utamakan lansia yang tinggal sendiri.</p>
            </div>
          </div>

          <div class="actor-card" style="border-left-color:#0F213B">
            <div class="actor-icon" style="background:#E6ECF4">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0F213B" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M3 10h18"/><path d="M5 6l7-3 7 3"/><path d="M6 10v11"/><path d="M10 10v11"/><path d="M14 10v11"/><path d="M18 10v11"/></svg>
            </div>
            <div class="actor-content">
              <span class="actor-name">OJK &amp; bank</span>
              <p class="actor-desc">Beri edukasi risiko saat lansia membuka rekening, sediakan kontak tepercaya, dan terapkan jeda transfer pertama.</p>
            </div>
          </div>

          <div class="actor-card" style="border-left-color:#C98A2B">
            <div class="actor-icon" style="background:#F6ECD9">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#9A6312" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
            </div>
            <div class="actor-content">
              <span class="actor-name">Platform &amp; Komdigi</span>
              <p class="actor-desc">Percepat label konten AI berbahasa Indonesia dan perketat verifikasi pengiklan layanan keuangan.</p>
            </div>
          </div>

          <div class="actor-card" style="border-left-color:#0E6359">
            <div class="actor-icon" style="background:#E3F1EE">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0E6359" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
            </div>
            <div class="actor-content">
              <span class="actor-name">IASC &amp; Polri</span>
              <p class="actor-desc">Buka layanan lapor telepon dengan operator manusia dan percepat blokir; baru 22,2% dana yang diblokir dikembalikan†.</p>
              <div class="mini-gauge">
                <div class="mini-gauge-bg"><div class="mini-gauge-fill"></div></div>
                <span class="mini-gauge-lbl">22,2% dana blokir kembali</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- S-C: Penutup -->
    <div class="closing-band">
      <p class="closing-text">Lansia sudah melangkah ke dunia digital. <span class="hi">Sekarang giliran kita hadir dan menjaga mereka tetap aman.</span></p>
      <div class="closing-mark">Yang terlambat<br>bukan mereka.</div>
    </div>

    <!-- S-D: Footer -->
    <footer class="footer">
      <div class="sdg-group">
        <div class="sdg-pill sdg-10"><span class="s-top">SDG</span><span class="s-num">10</span></div>
        <div class="sdg-pill sdg-16"><span class="s-top">SDG</span><span class="s-num">16</span></div>
        <div class="sdg-pill sdg-4"><span class="s-top">SDG</span><span class="s-num">4</span></div>
      </div>
      <div class="footer-sources">
        <b>Sumber data:</b> BPS (Statistik Penduduk Lanjut Usia 2021–2025; Statistik Telekomunikasi 2025) · OJK–LPS–BPS (SNLIK 2024–2026) · APJII (Survei Penetrasi Internet 2026) · Google Trends Indonesia (diakses 18 Des 2026) · †OJK-IASC dan GASA 2026 via rilis media. Catatan: belum ada data terbuka yang menyilangkan usia korban dengan modus deepfake, sehingga poster ini tidak mengklaim lansia sebagai mayoritas korban.
      </div>
      <div class="footer-id">
        <span class="tid">[NOMOR TIM]</span>
        <span class="evt">KIS ANAVA #21 UGM</span>
      </div>
    </footer>
  </section>

</div>
</body>
</html>
"""
    return html


def render_png():
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--user-data-dir=/tmp/chrome_anava_poster",
        "--window-size=1754,2640",
        "--force-device-scale-factor=2",
        f"--screenshot={PNG_RAW_PATH}",
        f"file://{HTML_PATH}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Chrome render failed: {res.stderr}")

    im = Image.open(PNG_RAW_PATH).convert("RGB")
    # Crop exact A3 300 ppi dimensions: 3508 x 4961
    if im.size != (3508, 4961):
        im = im.crop((0, 0, 3508, 4961))

    im.save(PNG_FINAL_PATH, format="PNG", dpi=(300, 300), optimize=True)
    size_mb = PNG_FINAL_PATH.stat().st_size / (1024 * 1024)
    print(f"Saved HTML: {HTML_PATH}")
    print(f"Saved PNG : {PNG_FINAL_PATH} ({im.size[0]}x{im.size[1]} px @ 300 ppi, {size_mb:.2f} MB)")


def main():
    html = build_html()
    HTML_PATH.write_text(html, encoding="utf-8")
    render_png()


if __name__ == "__main__":
    main()
