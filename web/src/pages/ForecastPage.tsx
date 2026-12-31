import React, { useState } from 'react';
import {
  CartesianGrid,
  Line,
  LineChart,
  ReferenceLine,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { FORECAST_SERIES } from '@/data/anavaData';

export const ForecastPage: React.FC = () => {
  const [scenario, setScenario] = useState<'ALL' | 'S1' | 'S2' | 'S3'>('ALL');

  return (
    <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6">
      <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
        Bagian III · Proyeksi 2045 & Skenario Risiko (RQ5)
      </p>
      <h1 className="font-editorial mt-2 text-4xl sm:text-5xl">
        Separuh lansia online menjelang 2030, waktu bersiap tinggal sebentar.
      </h1>
      <p className="mt-3 max-w-3xl text-sm text-stone-300 sm:text-base">
        Jika pola 2021–2025 berlanjut, separuh lansia 60+ akan online sekitar <strong>2028–2029</strong>, mencapai <strong>60,7%</strong> (80%: 54,4–68,1%) pada 2030 dan <strong>92,3%</strong> (80%: 87,8–96,9%) pada 2045—hampir menyamai penduduk nasional (94,8%).
      </p>

      {/* INTERACTIVE RECHARTS: PROYEKSI INTERNET & RISIKO */}
      <div className="mt-10 grid gap-6 lg:grid-cols-2">
        <div className="glass-panel rounded-2xl p-6">
          <h2 className="text-base font-bold">Proyeksi Akses Internet Lansia 60+ vs Nasional (2021–2045)</h2>
          <p className="mt-1 text-xs text-stone-400">Ensemble kurva-S (Logistik 0,52 + Gompertz 0,48), Monte Carlo 5.000×</p>
          <div className="mt-4 h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={FORECAST_SERIES}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                <XAxis dataKey="tahun" stroke="#9ca3af" fontSize={12} />
                <YAxis domain={[0, 100]} stroke="#9ca3af" fontSize={12} unit="%" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111827',
                    border: '1px solid rgba(255,255,255,0.15)',
                    borderRadius: '10px',
                    fontSize: '12px',
                  }}
                />
                <ReferenceLine y={50} stroke="#f59e0b" strokeDasharray="4 4" />
                <Line type="monotone" dataKey="nasional" name="Nasional 5+ (%)" stroke="#0d9488" strokeWidth={2.5} dot={{ r: 4 }} />
                <Line type="monotone" dataKey="lansiaMedian" name="Proyeksi Lansia 60+ (%)" stroke="#c85a3a" strokeWidth={3} dot={{ r: 4 }} />
                <Line type="monotone" dataKey="lansiaAktual" name="Aktual Lansia 60+ (%)" stroke="#f8fafc" strokeWidth={3} dot={{ r: 5 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
          <p className="mt-2 text-xs text-stone-400">
            Garis putus-putus 50% terlewati pada 2028–2029.
          </p>
        </div>

        <div className="glass-panel rounded-2xl p-6">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-base font-bold">Simulasi Risiko Korban Kejahatan (2025–2045)</h2>
              <p className="mt-1 text-xs text-stone-400">Target Stranas Kelanjutusiaan: 0,50%</p>
            </div>
            <div className="flex gap-1.5">
              {(['ALL', 'S1', 'S2', 'S3'] as const).map((s) => (
                <button
                  key={s}
                  type="button"
                  onClick={() => setScenario(s)}
                  className={`rounded-md px-2.5 py-1 text-xs font-semibold ${
                    scenario === s ? 'bg-terracotta-500 text-white' : 'bg-white/10 text-stone-300'
                  }`}
                >
                  {s === 'ALL' ? 'Semua' : s}
                </button>
              ))}
            </div>
          </div>

          <div className="mt-4 h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={FORECAST_SERIES}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                <XAxis dataKey="tahun" stroke="#9ca3af" fontSize={12} />
                <YAxis domain={[0, 3.2]} stroke="#9ca3af" fontSize={12} unit="%" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111827',
                    border: '1px solid rgba(255,255,255,0.15)',
                    borderRadius: '10px',
                    fontSize: '12px',
                  }}
                />
                <ReferenceLine y={0.5} stroke="#9ca3af" strokeDasharray="4 4" />
                {(scenario === 'ALL' || scenario === 'S1') && (
                  <Line type="monotone" dataKey="s1" name="S1 Tanpa perlindungan baru (2,88%)" stroke="#c85a3a" strokeWidth={3} />
                )}
                {(scenario === 'ALL' || scenario === 'S2') && (
                  <Line type="monotone" dataKey="s2" name="S2 Perlindungan bertahap (0,48%)" stroke="#f59e0b" strokeWidth={3} />
                )}
                {(scenario === 'ALL' || scenario === 'S3') && (
                  <Line type="monotone" dataKey="s3" name="S3 Intervensi kuat 2027 (0,39%)" stroke="#10b981" strokeWidth={3} />
                )}
              </LineChart>
            </ResponsiveContainer>
          </div>
          <p className="mt-2 text-xs text-stone-400">
            Batasan: Data historis BPS 2018–2025 mengukur kejahatan umum (bukan khusus penipuan digital).
          </p>
        </div>
      </div>

      {/* GAMBAR ASLI FIG11, FIG15, FIG16 */}
      <div className="mt-10 grid gap-6 md:grid-cols-3">
        <div className="glass-panel rounded-2xl p-4">
          <img src="/figures/fig11_forecast_internet_2045.png" alt="Fig 11 Proyeksi Internet 2045" className="w-full rounded-xl" />
          <p className="mt-2 text-xs text-stone-400">Fig 11 · Panel kanan menyoroti lansia 60+ vs penduduk 5+.</p>
        </div>
        <div className="glass-panel rounded-2xl p-4">
          <img src="/figures/fig15_risiko_penipuan_lansia_2045.png" alt="Fig 15 Skenario Risiko 2045" className="w-full rounded-xl" />
          <p className="mt-2 text-xs text-stone-400">Fig 15 · Panel kiri menampilkan 3 skenario S1–S3 (bahan babak final).</p>
        </div>
        <div className="glass-panel rounded-2xl p-4">
          <img src="/figures/fig16_uji_model_lansia.png" alt="Fig 16 Uji Model Lansia" className="w-full rounded-xl" />
          <p className="mt-2 text-xs text-stone-400">Fig 16 · Uji asumsi & evaluasi model proyeksi lansia.</p>
        </div>
      </div>
    </div>
  );
};
