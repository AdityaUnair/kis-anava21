import React from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  BookOpen,
  HeartHandshake,
  MapPin,
  ShieldAlert,
  TrendingUp,
} from 'lucide-react';
import {
  Area,
  CartesianGrid,
  ComposedChart,
  Line,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { NusantaraGlobe3D } from '@/components/3d/NusantaraGlobe3D';
import { PhoneCall3D } from '@/components/3d/PhoneCall3D';
import { TiltCard3D } from '@/components/3d/TiltCard3D';
import {
  FOUR_DOORS,
  INTERNET_TREND_SERIES,
  KASIH_STEPS,
  TOP_8_PROVINCES,
} from '@/data/anavaData';

const MODULES = [
  { to: '/peta', title: 'Peta & Tipologi', desc: '38 provinsi · 8 prioritas stabil', icon: MapPin },
  { to: '/ancaman', title: 'Ancaman AI', desc: '4 pintu jebakan & gunung es', icon: ShieldAlert },
  { to: '/proyeksi', title: 'Proyeksi 2045', desc: 'Separuh lansia online 2028–2029', icon: TrendingUp },
  { to: '/solusi', title: 'Solusi KASIH', desc: 'Kartu keluarga & 4 aktor sistem', icon: HeartHandshake },
  { to: '/metodologi', title: 'SWOT & Q&A Juri', desc: 'Claims register & transparansi', icon: BookOpen },
];

export const HomePage: React.FC<{ isDark: boolean }> = ({ isDark }) => {
  return (
    <div>
      {/* HERO SECTION (HEADER 15%) */}
      <section className="relative overflow-hidden px-4 pb-14 pt-10 sm:px-6 lg:pt-16">
        <div className="mx-auto grid max-w-7xl items-center gap-10 lg:grid-cols-12">
          <div className="lg:col-span-7">
            <div className="inline-flex items-center gap-2 rounded-full border border-terracotta-500/30 bg-terracotta-500/10 px-3.5 py-1 text-xs font-medium text-terracotta-500">
              <span>Transformasi Digital</span>
              <span>·</span>
              <span>Indonesia dalam Data</span>
            </div>

            <h1 className="font-editorial mt-5 text-4xl leading-[1.08] tracking-tight sm:text-6xl">
              Mereka tak tertinggal di masa tenang,{' '}
              <span className="italic text-terracotta-500">kita terlambat saat ancaman datang.</span>
            </h1>

            <p className="mt-5 max-w-2xl text-base leading-relaxed text-stone-300 sm:text-lg">
              Di usia senja, orang tua kita hanya mencoba belajar agar tak terasa asing di zaman anak-anaknya. Dalam empat tahun, porsi lansia 60+ yang mengakses internet melonjak{' '}
              <strong className="text-white">2,4 kali lipat</strong> dari{' '}
              <strong className="text-terracotta-500">14,10%</strong> (2021) menjadi{' '}
              <strong className="text-terracotta-500">34,13%</strong> (2025)—dari 14 menjadi 34 dari setiap 100 lansia. Mereka sudah datang, tetapi perlindungan di sekitar mereka belum ikut datang.
            </p>

            <div className="mt-7 flex flex-wrap items-center gap-3">
              <Link
                to="/solusi"
                className="inline-flex items-center gap-2 rounded-xl bg-terracotta-500 px-5 py-3 text-sm font-semibold text-white shadow-lg shadow-terracotta-500/25 transition hover:bg-terracotta-600"
              >
                Lihat Kartu Perlindungan KASIH <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                to="/peta"
                className="inline-flex items-center gap-2 rounded-xl border border-white/15 bg-white/5 px-5 py-3 text-sm font-medium text-stone-200 transition hover:bg-white/10"
              >
                Jelajahi Peta 3D Provinsi
              </Link>
            </div>

            <div className="mt-8 grid max-w-xl grid-cols-3 gap-3">
              <div className="glass-panel rounded-xl p-3.5">
                <p className="font-mono text-xl font-bold text-terracotta-500 sm:text-2xl">24,7%</p>
                <p className="mt-0.5 text-xs text-stone-400">Pertumbuhan internet lansia / tahun</p>
              </div>
              <div className="glass-panel rounded-xl p-3.5">
                <p className="font-mono text-xl font-bold text-amber-400 sm:text-2xl">30,5 pt</p>
                <p className="mt-0.5 text-xs text-stone-400">Celah inklusi vs literasi (51–79 thn)</p>
              </div>
              <div className="glass-panel rounded-xl p-3.5">
                <p className="font-mono text-xl font-bold text-emerald-400 sm:text-2xl">52,23%</p>
                <p className="mt-0.5 text-xs text-stone-400">Lansia memegang HP (rawan telepon)</p>
              </div>
            </div>
          </div>

          <div className="lg:col-span-5">
            <NusantaraGlobe3D isDark={isDark} />
            <p className="mt-2 text-center font-mono text-xs text-stone-400">
              GLOBE 3D INTERAKTIF · 38 PROVINSI INDONESIA · GESER UNTUK MEMUTAR
            </p>
          </div>
        </div>

        {/* MODULE STRIP */}
        <div className="mx-auto mt-12 grid max-w-7xl gap-3 sm:grid-cols-2 lg:grid-cols-5">
          {MODULES.map(({ to, title, desc, icon: Icon }) => (
            <Link
              key={to}
              to={to}
              className="glass-panel group flex items-start gap-3 rounded-xl p-4 transition hover:-translate-y-0.5 hover:border-terracotta-500/40"
            >
              <span className="rounded-lg bg-terracotta-500/15 p-2 text-terracotta-500">
                <Icon className="h-5 w-5" />
              </span>
              <div>
                <p className="text-sm font-semibold group-hover:text-terracotta-500">{title}</p>
                <p className="mt-0.5 text-xs text-stone-400">{desc}</p>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* BAGIAN II: LATAR BELAKANG (RQ1) + 3D PHONE CALL */}
      <section className="border-t border-white/10 px-4 py-16 sm:px-6">
        <div className="mx-auto max-w-7xl">
          <div className="grid items-center gap-12 lg:grid-cols-12">
            <div className="lg:col-span-7">
              <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
                Bagian II · Latar Belakang (RQ1)
              </p>
              <h2 className="font-editorial mt-2 text-3xl sm:text-5xl">
                Mereka mengejar zaman, <span className="text-terracotta-500">perlindungan tertinggal.</span>
              </h2>
              <p className="mt-4 text-sm leading-relaxed text-stone-300 sm:text-base">
                Mereka tak diam di usia senja, tapi dibiarkan mengejar zaman dengan kerentanan yang tak merata lintas umur, jenis kelamin, disabilitas, dan pengeluaran. Ponsel lebih dulu sampai di genggaman sebelum mereka akrab dengan internet maupun rekening. Di celah antara <strong>90,51%</strong> inklusi keuangan dan <strong>60,01%</strong> literasi (usia 51–79 tahun), suara tiruan AI menembus lewat panggilan biasa—meniru suara yang paling mereka percaya dan rindukan.
              </p>

              <div className="glass-panel mt-6 rounded-2xl p-5">
                <div className="mb-3 flex items-center justify-between">
                  <p className="text-sm font-semibold">Lansia 60+ vs Penduduk 5+ (% Akses Internet)</p>
                  <span className="font-mono text-xs text-stone-400">BPS Susenas 2021–2025</span>
                </div>
                <div className="h-64 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={INTERNET_TREND_SERIES}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                      <XAxis dataKey="tahun" stroke="#9ca3af" fontSize={12} />
                      <YAxis domain={[0, 90]} stroke="#9ca3af" fontSize={12} unit="%" />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#111827',
                          border: '1px solid rgba(255,255,255,0.15)',
                          borderRadius: '10px',
                          fontSize: '12px',
                        }}
                      />
                      <Area
                        type="monotone"
                        dataKey="penduduk"
                        name="Penduduk 5+ (%)"
                        stroke="#38bdf8"
                        fill="#38bdf8"
                        fillOpacity={0.1}
                        strokeWidth={2.5}
                      />
                      <Line
                        type="monotone"
                        dataKey="lansia"
                        name="Lansia 60+ (%)"
                        stroke="#c85a3a"
                        strokeWidth={3}
                        dot={{ r: 5, fill: '#c85a3a' }}
                      />
                    </ComposedChart>
                  </ResponsiveContainer>
                </div>
                <p className="mt-2 text-xs text-stone-400">
                  Jarak dengan penduduk 5+ menyempit dari 47,1 menjadi 43,5 poin (2022–2025), tetapi masih lebar.
                </p>
              </div>
            </div>

            <div className="lg:col-span-5">
              <PhoneCall3D />
            </div>
          </div>
        </div>
      </section>

      {/* RINGKASAN 3D TILT: RQ2 + RQ3 + RQ4 */}
      <section className="border-t border-white/10 bg-black/20 px-4 py-16 sm:px-6">
        <div className="mx-auto max-w-7xl">
          <div className="mb-10 flex flex-wrap items-end justify-between gap-4">
            <div>
              <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
                Temuan Utama · 3D Interactive Cards
              </p>
              <h2 className="font-editorial mt-2 text-3xl sm:text-4xl">
                Empat fakta yang tidak boleh menunggu
              </h2>
            </div>
            <Link to="/ancaman" className="text-sm font-medium text-terracotta-500 hover:underline">
              Buka analisis lengkap →
            </Link>
          </div>

          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <TiltCard3D className="glass-panel p-6">
              <p className="font-mono text-xs text-terracotta-500">RQ2 · 8 PROVINSI PRIORITAS</p>
              <h3 className="mt-2 text-lg font-bold">Risiko Tersebar Nasional</h3>
              <p className="mt-2 text-sm text-stone-300">
                {TOP_8_PROVINCES.slice(0, 4).map((p) => p.name).join(', ')}, dan 4 provinsi lainnya stabil di 10 besar pada ≥90% dari 5.000 simulasi.
              </p>
              <Link to="/peta" className="mt-4 inline-block text-xs font-semibold text-terracotta-500">
                Lihat 38 provinsi →
              </Link>
            </TiltCard3D>

            <TiltCard3D className="glass-panel p-6">
              <p className="font-mono text-xs text-amber-400">RQ3 · 4 PINTU JEBAKAN</p>
              <h3 className="mt-2 text-lg font-bold">Wajah & Suara Dipalsukan</h3>
              <p className="mt-2 text-sm text-stone-300">
                {FOUR_DOORS.map((d) => d.title).join(', ')}. Pencarian video AI melonjak (indeks 26 → 66) pada Agustus 2024.
              </p>
              <Link to="/ancaman" className="mt-4 inline-block text-xs font-semibold text-amber-400">
                Lihat 2 modus & gunung es →
              </Link>
            </TiltCard3D>

            <TiltCard3D className="glass-panel p-6">
              <p className="font-mono text-xs text-sky-400">RQ5 · JENDELA WAKTU</p>
              <h3 className="mt-2 text-lg font-bold">Separuh Online 2028–2029</h3>
              <p className="mt-2 text-sm text-stone-300">
                Tahun 2030 mencapai 60,7% dan 92,3% pada 2045. Tanpa perlindungan baru, risiko korban naik hingga 2,88%.
              </p>
              <Link to="/proyeksi" className="mt-4 inline-block text-xs font-semibold text-sky-400">
                Simulasikan S1–S3 →
              </Link>
            </TiltCard3D>

            <TiltCard3D className="glass-panel p-6">
              <p className="font-mono text-xs text-emerald-400">RQ4 · SOLUSI K.A.S.I.H.</p>
              <h3 className="mt-2 text-lg font-bold">Tutup Dulu, Lalu Tanya</h3>
              <p className="mt-2 text-sm text-stone-300">
                {KASIH_STEPS.map((s) => s.title).join(' · ')}. Didukung Posyandu, OJK/Bank, Komdigi, dan IASC/Polri.
              </p>
              <Link to="/solusi" className="mt-4 inline-block text-xs font-semibold text-emerald-400">
                Buka Kartu KASIH →
              </Link>
            </TiltCard3D>
          </div>
        </div>
      </section>
    </div>
  );
};
