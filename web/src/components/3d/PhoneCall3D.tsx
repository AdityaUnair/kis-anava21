import React, { useState } from 'react';
import { PhoneIncoming, PhoneOff, ShieldCheck, Sparkles, Volume2 } from 'lucide-react';

export const PhoneCall3D: React.FC = () => {
  const [shieldActive, setShieldActive] = useState(false);
  const [tilt, setTilt] = useState({ rx: -4, ry: 8 });

  const onMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    const ry = ((e.clientX - r.left) / r.width - 0.5) * 20;
    const rx = -((e.clientY - r.top) / r.height - 0.5) * 16;
    setTilt({ rx, ry });
  };

  return (
    <div
      onMouseMove={onMove}
      onMouseLeave={() => setTilt({ rx: -4, ry: 8 })}
      className="perspective-1200 flex flex-col items-center justify-center py-4"
    >
      <div
        style={{
          transform: `rotateX(${tilt.rx}deg) rotateY(${tilt.ry}deg)`,
          transition: 'transform 260ms cubic-bezier(0.22, 1, 0.36, 1)',
        }}
        className="preserve-3d relative w-[290px] rounded-[2.2rem] border border-white/15 bg-gradient-to-b from-slate-900 via-slate-950 to-black p-3.5 shadow-[0_30px_80px_-15px_rgba(200,90,58,0.35)]"
      >
        <div className="mx-auto mb-3 h-1.5 w-16 rounded-full bg-white/15" />

        <div className="relative overflow-hidden rounded-[1.5rem] border border-white/10 bg-slate-950/90 p-5">
          {!shieldActive ? (
            <>
              <div className="flex items-center justify-between text-[11px] font-mono text-terracotta-500">
                <span className="flex items-center gap-1.5">
                  <span className="h-2 w-2 animate-ping rounded-full bg-terracotta-500" />
                  PANGGILAN MASUK · AI CLONE
                </span>
                <span>00:14</span>
              </div>

              <div className="my-5 flex flex-col items-center text-center">
                <div className="relative mb-3 flex h-20 w-20 items-center justify-center rounded-full border border-terracotta-500/40 bg-terracotta-500/10">
                  <div className="animate-pulse-ring absolute inset-0 rounded-full border border-terracotta-500/50" />
                  <Volume2 className="h-8 w-8 text-terracotta-500" />
                </div>
                <p className="text-base font-semibold text-white">“Halo Nek, ini Raka…”</p>
                <p className="mt-1.5 text-xs leading-relaxed text-stone-400">
                  Suara yang paling mereka rindukan, ditiru dalam hitungan detik—meminta transfer darurat saat mereka panik sendirian.
                </p>
              </div>

              <div className="grid grid-cols-2 gap-2 text-center text-[11px]">
                <div className="rounded-xl border border-white/10 bg-white/5 px-2 py-2 text-stone-300">
                  <PhoneIncoming className="mx-auto mb-1 h-4 w-4 text-terracotta-500" />
                  52,23% Lansia Pakai HP
                </div>
                <div className="rounded-xl border border-white/10 bg-white/5 px-2 py-2 text-stone-300">
                  <Sparkles className="mx-auto mb-1 h-4 w-4 text-amber-400" />
                  Suara & Video AI
                </div>
              </div>
            </>
          ) : (
            <div className="py-3 text-center">
              <div className="mx-auto mb-3 flex h-16 w-16 items-center justify-center rounded-full border border-emerald-500/40 bg-emerald-500/15">
                <ShieldCheck className="h-8 w-8 text-emerald-400" />
              </div>
              <p className="text-base font-semibold text-emerald-300">Tameng K.A.S.I.H. Aktif</p>
              <p className="mt-2 text-xs leading-relaxed text-stone-300">
                “Ada yang minta uang lewat telepon atau video? <strong>Tutup dulu, lalu telepon anak, cucu, atau orang tepercaya.</strong>”
              </p>
              <div className="mt-4 rounded-xl border border-emerald-500/30 bg-emerald-500/10 p-2.5 text-[11px] text-emerald-200">
                Stop · Hubungi Balik · Konfirmasi · Sandi Keluarga
              </div>
            </div>
          )}

          <button
            type="button"
            onClick={() => setShieldActive((s) => !s)}
            className="mt-4 flex w-full items-center justify-center gap-2 rounded-xl bg-terracotta-500 px-3 py-2.5 text-xs font-semibold text-white transition hover:bg-terracotta-600"
          >
            {shieldActive ? (
              <>
                <PhoneIncoming className="h-4 w-4" /> Simulasikan Ancaman AI
              </>
            ) : (
              <>
                <PhoneOff className="h-4 w-4" /> Tutup Dulu & Aktifkan KASIH
              </>
            )}
          </button>
        </div>

        <p className="mt-2.5 text-center font-mono text-[10px] text-stone-500">
          INTERAKTIF 3D · GERAKKAN KURSOR
        </p>
      </div>
    </div>
  );
};
