import React, { useState } from 'react';
import { CheckCircle2, Heart, Shield, Users } from 'lucide-react';
import { KASIH_STEPS, STAKEHOLDERS } from '@/data/anavaData';
import { TiltCard3D } from '@/components/3d/TiltCard3D';
import { PhoneCall3D } from '@/components/3d/PhoneCall3D';

export const SolutionPage: React.FC = () => {
  const [phase, setPhase] = useState<'semua' | 'Sebelum' | 'Saat Curiga' | 'Telanjur'>('semua');

  return (
    <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6">
      <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
        Bagian IV · Solusi & Kesimpulan (RQ4)
      </p>
      <h1 className="font-editorial mt-2 text-4xl sm:text-5xl">
        K.A.S.I.H. dari rumah, dijaga oleh sistem di sekitarnya.
      </h1>
      <p className="mt-3 max-w-3xl text-sm text-stone-300 sm:text-base">
        Lansia tidak perlu belajar mencari cacat pada video atau suara AI. Cukup satu kebiasaan untuk semua pintu (telepon, tautan, video, gambar): <strong>berhenti dulu, lalu tanya anak, cucu, atau orang tepercaya.</strong>
      </p>

      {/* KARTU KASIH INTERAKTIF + PHONE 3D */}
      <div className="mt-10 grid items-center gap-10 lg:grid-cols-12">
        <div className="lg:col-span-7">
          <div className="glass-panel rounded-3xl border-emerald-500/30 p-6 sm:p-8">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-2 text-emerald-400">
                <Heart className="h-5 w-5" />
                <span className="font-mono text-xs font-bold uppercase tracking-wider">
                  KARTU KELUARGA · TEMPEL DI RUMAH
                </span>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {(['semua', 'Sebelum', 'Saat Curiga', 'Telanjur'] as const).map((tab) => (
                  <button
                    key={tab}
                    type="button"
                    onClick={() => setPhase(tab)}
                    className={`rounded-lg px-2.5 py-1 text-xs font-semibold transition ${
                      phase === tab ? 'bg-emerald-500 text-slate-950' : 'bg-white/10 text-stone-300'
                    }`}
                  >
                    {tab === 'semua' ? 'Semua' : tab}
                  </button>
                ))}
              </div>
            </div>

            {phase === 'Telanjur' ? (
              <div className="mt-6 rounded-2xl border border-terracotta-500/30 bg-terracotta-500/10 p-5">
                <h3 className="text-lg font-bold text-terracotta-500">Kalau Telanjur Terjadi</h3>
                <p className="mt-2 text-sm leading-relaxed text-stone-200">
                  1. Segera <strong>telepon bank</strong> untuk pemblokiran.<br />
                  2. <strong>Lapor ke IASC</strong> (Indonesia Anti-Scam Centre).<br />
                  3. <strong>Cerita ke keluarga tanpa dimarahi</strong>—rasa malu justru membuat penipuan berulang.
                </p>
              </div>
            ) : (
              <div className="mt-6 space-y-3">
                {KASIH_STEPS.filter((s) =>
                  phase === 'semua'
                    ? true
                    : phase === 'Sebelum'
                    ? s.phase === 'Sebelum Kejadian'
                    : s.phase === 'Saat Curiga'
                ).map((item) => (
                  <div
                    key={item.letter}
                    className="flex items-start gap-4 rounded-2xl border border-white/10 bg-white/5 p-4"
                  >
                    <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-emerald-500/20 font-mono text-lg font-bold text-emerald-400">
                      {item.letter}
                    </span>
                    <div>
                      <div className="flex items-center gap-2">
                        <h3 className="text-base font-bold">{item.title}</h3>
                        <span className="rounded-full bg-white/10 px-2 py-0.5 text-[10px] text-stone-300">
                          {item.phase}
                        </span>
                      </div>
                      <p className="mt-1 text-xs leading-relaxed text-stone-300">{item.detail}</p>
                    </div>
                  </div>
                ))}
              </div>
            )}

            <div className="mt-6 grid gap-3 border-t border-white/10 pt-5 text-xs text-stone-300 sm:grid-cols-2">
              <div className="flex items-start gap-2">
                <Users className="mt-0.5 h-4 w-4 shrink-0 text-emerald-400" />
                <span>
                  <strong>Sasaran:</strong> Lansia 60+ pemakai HP/rekening. Lansia tinggal sendiri didahulukan (DIY, Kalsel, NTB).
                </span>
              </div>
              <div className="flex items-start gap-2">
                <Shield className="mt-0.5 h-4 w-4 shrink-0 text-emerald-400" />
                <span>
                  <strong>Fokus per tipe:</strong> T3 dibantu tetangga/kader untuk Konfirmasi; T2 dibantu mengatur HP aman.
                </span>
              </div>
            </div>
          </div>
        </div>

        <div className="lg:col-span-5">
          <PhoneCall3D />
        </div>
      </div>

      {/* 5 STAKEHOLDER + UKURAN KEBERHASILAN */}
      <div className="mt-14">
        <h2 className="text-2xl font-bold">Keluarga Tidak Bisa Sendirian (5 Stakeholder & Ukuran Keberhasilan)</h2>
        <p className="mt-1 text-sm text-stone-400">
          Ukuran keberhasilan adalah usulan tim; efektivitas solusi belum diuji di lapangan.
        </p>

        <div className="mt-6 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          {STAKEHOLDERS.map((s) => (
            <TiltCard3D key={s.actor} className="glass-panel p-6">
              <h3 className="text-lg font-bold text-terracotta-500">{s.actor}</h3>
              <p className="mt-2 text-sm leading-relaxed text-stone-200">{s.action}</p>
              <div className="mt-4 space-y-1.5 border-t border-white/10 pt-3 text-xs">
                <p className="text-stone-400">
                  <strong>Dasar data:</strong> {s.evidence}
                </p>
                <p className="flex items-start gap-1.5 text-emerald-400">
                  <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                  <span>
                    <strong>Target:</strong> {s.metric}
                  </span>
                </p>
              </div>
            </TiltCard3D>
          ))}
        </div>
      </div>

      {/* KESIMPULAN */}
      <div className="glass-panel mt-14 rounded-3xl border-terracotta-500/30 p-8 text-center">
        <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">Kesimpulan</p>
        <h2 className="font-editorial mx-auto mt-3 max-w-3xl text-3xl sm:text-4xl">
          Lansia sudah melangkah ke dunia digital, dan separuhnya diperkirakan online sekitar 2028–2029.
        </h2>
        <p className="mx-auto mt-4 max-w-2xl text-sm leading-relaxed text-stone-300">
          Waktu bersiapnya tinggal sebentar. Mulai dari rumah dengan <strong>KASIH</strong>: berhenti dulu, lalu tanya. Kuatkan lewat simulasi rutin di komunitas serta pengaman di bank dan platform.
        </p>
      </div>
    </div>
  );
};
