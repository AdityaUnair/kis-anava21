import React, { useState } from 'react';
import {
  GLOBE_MARKERS_38,
  TOP_8_PROVINCES,
  TYPOLOGY_META,
  type TypologyCode,
} from '@/data/anavaData';
import { NusantaraGlobe3D } from '@/components/3d/NusantaraGlobe3D';
import { TiltCard3D } from '@/components/3d/TiltCard3D';

export const MapPage: React.FC<{ isDark: boolean }> = ({ isDark }) => {
  const [filter, setFilter] = useState<'ALL' | TypologyCode>('ALL');

  const filtered =
    filter === 'ALL'
      ? GLOBE_MARKERS_38
      : GLOBE_MARKERS_38.filter((p) => p.typology === filter);

  return (
    <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6">
      <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
        Bagian III · Peta Kerentanan & Tipologi (RQ2)
      </p>
      <h1 className="font-editorial mt-2 text-4xl sm:text-5xl">
        Di provinsi mana lansia paling terpapar dan rentan?
      </h1>
      <p className="mt-3 max-w-3xl text-sm text-stone-300 sm:text-base">
        Indeks Kerentanan Digital-Finansial Lansia (IKDL) menggabungkan paparan (internet, HP, rekening) dan kerentanan (lama sekolah, tinggal sendiri, 40% pengeluaran terbawah). Risiko tersebar nasional (Moran&apos;s I = 0,10, p = 0,07), bukan mengelompok di satu pulau saja.
      </p>

      <div className="mt-10 grid items-center gap-8 lg:grid-cols-12">
        <div className="glass-panel rounded-2xl p-6 lg:col-span-5">
          <NusantaraGlobe3D isDark={isDark} />
          <p className="mt-2 text-center font-mono text-xs text-stone-400">
            Titik besar = 8 Provinsi Prioritas Stabil · Warna = Tipologi K-Means
          </p>
        </div>

        <div className="lg:col-span-7">
          <div className="glass-panel overflow-hidden rounded-2xl p-4">
            <img
              src="/figures/fig17_peta_kebutuhan_lansia.png"
              alt="Peta Kebutuhan Perlindungan Lansia per Provinsi"
              className="w-full rounded-xl object-contain"
            />
            <p className="mt-3 text-xs text-stone-400">
              Catatan: Peta menunjukkan indeks paparan × kerentanan, bukan jumlah korban penipuan aktual.
            </p>
          </div>
        </div>
      </div>

      {/* 8 PROVINSI PRIORITAS */}
      <div className="mt-12">
        <h2 className="text-xl font-bold">Pin 1–8: Delapan Provinsi Prioritas Stabil (≥90% dari 5.000 simulasi)</h2>
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {TOP_8_PROVINCES.map((p) => (
            <TiltCard3D key={p.name} className="glass-panel p-4">
              <div className="flex items-center justify-between">
                <span className="font-mono text-xs font-bold text-terracotta-500">#{p.rank}</span>
                <span className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${TYPOLOGY_META[p.typology].hex}`}>
                  {p.typology}
                </span>
              </div>
              <h3 className="mt-2 text-base font-bold">{p.name}</h3>
              <div className="mt-2 flex justify-between font-mono text-xs text-stone-400">
                <span>IKDL: {p.ikdl.toFixed(2)}</span>
                <span>Internet: {p.internetPct}%</span>
              </div>
            </TiltCard3D>
          ))}
        </div>
      </div>

      {/* TIPOLOGI FILTER */}
      <div className="mt-12">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <h2 className="text-xl font-bold">Tipologi Kebutuhan Perlindungan (K-Means k=3 + 5 Outlier)</h2>
          <div className="flex flex-wrap gap-2">
            {(['ALL', 'T3', 'T2', 'T1', 'Khusus'] as const).map((code) => (
              <button
                key={code}
                type="button"
                onClick={() => setFilter(code)}
                className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                  filter === code
                    ? 'bg-terracotta-500 text-white'
                    : 'border border-white/10 bg-white/5 text-stone-300 hover:bg-white/10'
                }`}
              >
                {code === 'ALL' ? 'Semua Tipe' : code}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-5 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {(Object.keys(TYPOLOGY_META) as TypologyCode[]).map((code) => {
            const meta = TYPOLOGY_META[code];
            return (
              <div key={code} className="glass-panel rounded-2xl p-5">
                <span className={`inline-block rounded-full border px-2.5 py-0.5 text-xs font-semibold ${meta.hex}`}>
                  {meta.label} ({meta.count} prov)
                </span>
                <p className="mt-3 text-sm text-stone-300">{meta.description}</p>
                <p className="mt-2 text-xs font-medium text-stone-400">Fokus: {meta.focus}</p>
              </div>
            );
          })}
        </div>

        <div className="glass-panel mt-6 overflow-x-auto rounded-2xl p-4">
          <table className="w-full text-left text-sm">
            <thead className="border-b border-white/10 text-xs uppercase text-stone-400">
              <tr>
                <th className="px-3 py-2">Provinsi</th>
                <th className="px-3 py-2">Tipologi</th>
                <th className="px-3 py-2">IKDL</th>
                <th className="px-3 py-2">Internet Lansia</th>
                <th className="px-3 py-2">Tinggal Sendiri</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-white/5">
              {filtered.map((p) => (
                <tr key={p.name} className="hover:bg-white/5">
                  <td className="px-3 py-2.5 font-medium">
                    {p.rank ? `${p.rank}. ` : ''}
                    {p.name}
                    {p.note && <span className="ml-2 text-xs text-stone-400">({p.note})</span>}
                  </td>
                  <td className="px-3 py-2.5">
                    <span className={`rounded-full border px-2 py-0.5 text-xs ${TYPOLOGY_META[p.typology].hex}`}>
                      {p.typology}
                    </span>
                  </td>
                  <td className="px-3 py-2.5 font-mono">{p.ikdl.toFixed(2)}</td>
                  <td className="px-3 py-2.5 font-mono">{p.internetPct}%</td>
                  <td className="px-3 py-2.5 font-mono">{p.alonePct}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
