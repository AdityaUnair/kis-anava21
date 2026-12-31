import React from 'react';
import { FIGURE_GALLERY, JURY_QA, SWOT_ITEMS } from '@/data/anavaData';

export const MethodologyPage: React.FC = () => {
  return (
    <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6">
      <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
        Transparansi Ilmiah · SWOT · Galeri Grafik · Q&A Babak Final
      </p>
      <h1 className="font-editorial mt-2 text-4xl sm:text-5xl">
        Metodologi, Analisis SWOT & Bukti Visual
      </h1>

      {/* SWOT */}
      <section className="mt-10">
        <h2 className="text-xl font-bold">Analisis SWOT Riset KIS ANAVA #21</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-2">
          {SWOT_ITEMS.map((item) => (
            <div key={item.code} className={`rounded-2xl border p-5 ${item.tone}`}>
              <p className="font-mono text-xs font-bold uppercase tracking-wider">{item.label}</p>
              <p className="mt-2 text-sm leading-relaxed text-stone-200">{item.text}</p>
            </div>
          ))}
        </div>
      </section>

      {/* GALERI GRAFIK */}
      <section className="mt-14">
        <h2 className="text-xl font-bold">Galeri Grafik Resmi Analisis (`analysis/figures/`)</h2>
        <div className="mt-4 grid gap-6 md:grid-cols-2">
          {FIGURE_GALLERY.map((fig) => (
            <div key={fig.file} className="glass-panel rounded-2xl p-4">
              <img src={`/figures/${fig.file}`} alt={fig.title} className="w-full rounded-xl bg-white/95 object-contain" />
              <p className="mt-3 text-xs font-medium text-stone-300">{fig.title}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Q&A JURI */}
      <section className="mt-14">
        <h2 className="text-xl font-bold">Pertanyaan Juri yang Diantisipasi (Babak Final)</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-2">
          {JURY_QA.map((item) => (
            <div key={item.q} className="glass-panel rounded-2xl p-5">
              <h3 className="text-sm font-bold text-terracotta-500">{item.q}</h3>
              <p className="mt-2 text-sm leading-relaxed text-stone-300">{item.a}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
};
