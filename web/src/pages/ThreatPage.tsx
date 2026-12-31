import React from 'react';
import { AlertTriangle, ExternalLink, Phone, ShieldCheck, Video } from 'lucide-react';
import { TiltCard3D } from '@/components/3d/TiltCard3D';
import { FOUR_DOORS } from '@/data/anavaData';

export const ThreatPage: React.FC = () => {
  return (
    <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6">
      <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
        Bagian III · Ancaman AI & Gunung Es Pelaporan (RQ3)
      </p>
      <h1 className="font-editorial mt-2 text-4xl sm:text-5xl">
        Wajah dan suara orang tercinta kini bisa dipalsukan.
      </h1>
      <p className="mt-3 max-w-3xl text-sm text-stone-300 sm:text-base">
        Pencarian <em>video AI</em> melonjak tajam pada Agustus 2024 (indeks 26 → 66 dalam sebulan), sementara minat <em>suara AI</em> (rerata 1,3 → 7,2) dan <em>deepfake</em> (2,4 → 4,9) terus merangkak naik. Penipu tidak lagi menunggu korban paham teknologi—mereka masuk lewat empat pintu sehari-hari.
      </p>

      {/* 4 PINTU JEBAKAN */}
      <div className="mt-10">
        <h2 className="text-xl font-bold">Empat Pintu Jebakan (Tanpa Klaim Persentase per Kanal)</h2>
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {FOUR_DOORS.map((d, i) => (
            <TiltCard3D key={d.title} className="glass-panel p-5">
              <span className="font-mono text-xs text-terracotta-500">PINTU 0{i + 1}</span>
              <h3 className="mt-1.5 text-base font-bold">{d.title}</h3>
              <p className="mt-2 text-xs leading-relaxed text-stone-300">{d.desc}</p>
            </TiltCard3D>
          ))}
        </div>
      </div>

      {/* 2 MODUS UTAMA */}
      <div className="mt-12 grid gap-6 md:grid-cols-2">
        <TiltCard3D className="glass-panel border-amber-500/30 p-6">
          <div className="flex items-center gap-2 text-amber-400">
            <Video className="h-5 w-5" />
            <span className="font-mono text-xs font-bold uppercase">Modus A · Deepfake Tokoh Publik</span>
          </div>
          <h3 className="mt-2 text-xl font-bold">Tawaran Investasi, Bansos, atau Obat Palsu</h3>
          <p className="mt-2 text-sm leading-relaxed text-stone-300">
            Wajah dan suara tokoh yang dihormati direkayasa untuk meyakinkan korban agar mentransfer uang atau mengklik tautan berbahaya. Menurut OJK†, investasi memakai <em>deepfake</em> tokoh publik merupakan modus AI terbanyak.
          </p>
        </TiltCard3D>

        <TiltCard3D className="glass-panel border-terracotta-500/30 p-6">
          <div className="flex items-center gap-2 text-terracotta-500">
            <Phone className="h-5 w-5" />
            <span className="font-mono text-xs font-bold uppercase">Modus B · Kloning Suara Keluarga</span>
          </div>
          <h3 className="mt-2 text-xl font-bold">Suara Anak atau Cucu yang Panik Minta Transfer</h3>
          <p className="mt-2 text-sm leading-relaxed text-stone-300">
            Hanya berbekal sampel suara singkat, penipu menelepon lewat panggilan biasa dan meniru suara cucu atau anak yang mengaku sedang celaka. Di momen panik, rasa sayang orang tua dimanfaatkan sebelum sempat berpikir panjang.
          </p>
        </TiltCard3D>
      </div>

      {/* GUNUNG ES & GRAFIK */}
      <div className="mt-12 grid gap-8 lg:grid-cols-12">
        <div className="glass-panel rounded-2xl p-6 lg:col-span-5">
          <h2 className="text-lg font-bold">Fenomena Gunung Es & Kesiapan Lansia</h2>
          <div className="mt-4 space-y-4">
            <div className="rounded-xl border border-white/10 bg-white/5 p-4">
              <p className="font-mono text-2xl font-bold text-terracotta-500">±1.088 / hari†</p>
              <p className="mt-1 text-xs text-stone-300">
                Laporan penipuan masuk ke IASC, namun yang tercatat memakai AI baru <strong>1.379 kasus (0,23%)†</strong> s.d. Juni 2026.
              </p>
            </div>
            <div className="rounded-xl border border-white/10 bg-white/5 p-4">
              <p className="font-mono text-2xl font-bold text-amber-400">22,2%† Dana Kembali</p>
              <p className="mt-1 text-xs text-stone-300">
                Baru Rp210,89 miliar yang kembali dari Rp950,98 miliar dana diblokir IASC. Survei GASA 2026 mencatat <strong>70% pernah terpapar†</strong>.
              </p>
            </div>
            <div className="rounded-xl border border-emerald-500/25 bg-emerald-500/5 p-4">
              <div className="flex items-center gap-2 text-emerald-400">
                <ShieldCheck className="h-4 w-4" />
                <span className="font-mono text-xs font-bold">APJII 2026 · FITUR ANTI-PENIPUAN</span>
              </div>
              <p className="mt-1 text-sm font-semibold">Pre-Boomers 28,9% vs Gen Z 23,2%</p>
              <p className="mt-1 text-xs text-stone-300">
                Porsi jawaban memilih fitur anti-penipuan sebagai fitur terpenting justru paling tinggi pada generasi tertua.
              </p>
            </div>
          </div>
        </div>

        <div className="glass-panel rounded-2xl p-5 lg:col-span-7">
          <img
            src="/figures/fig07_google_trends.png"
            alt="Google Trends Video AI, Suara AI, dan Deepfake"
            className="w-full rounded-xl object-contain"
          />
          <div className="mt-4 flex items-start gap-2.5 rounded-xl border border-amber-500/25 bg-amber-500/10 p-3.5 text-xs text-amber-200">
            <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-400" />
            <p>
              <strong>Batasan Jujur:</strong> Belum ada data terbuka yang menyilangkan usia korban dengan modus <em>deepfake</em> (kami tidak mengklaim mayoritas korban adalah lansia). Angka bertanda † berasal dari pemberitaan media atas rilis IASC/GASA.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};
