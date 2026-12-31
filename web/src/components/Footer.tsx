import React from 'react';
import { Link } from 'react-router-dom';

export const Footer: React.FC = () => {
  return (
    <footer className="border-t border-white/10 bg-black/30 px-4 py-12 sm:px-6">
      <div className="mx-auto max-w-7xl">
        <div className="grid gap-8 md:grid-cols-3">
          <div>
            <p className="font-mono text-xs uppercase tracking-widest text-terracotta-500">
              KIS ANAVA #21 · FMIPA UGM
            </p>
            <h3 className="font-editorial mt-2 text-2xl text-white">
              Mereka tak tertinggal di masa tenang, kita terlambat saat ancaman datang.
            </h3>
            <p className="mt-2 text-sm text-stone-400">
              Subtema: Digital Transformation · Tim IRIS MANOVA.
            </p>
          </div>

          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-stone-300">
              Keterkaitan SDGs
            </p>
            <div className="mt-3 flex flex-wrap gap-2">
              <span className="rounded-md bg-[#DD1367] px-2.5 py-1 text-xs font-bold text-white">
                SDG 10 · Inklusi Lansia
              </span>
              <span className="rounded-md bg-[#C5192D] px-2.5 py-1 text-xs font-bold text-white">
                SDG 4 · Kecakapan Digital
              </span>
              <span className="rounded-md bg-[#00689D] px-2.5 py-1 text-xs font-bold text-white">
                SDG 16 · Institusi & Perlindungan
              </span>
            </div>
            <p className="mt-3 text-xs text-stone-400">
              Sumber: BPS (Susenas Lansia 2021–2025, Statistik Telekomunikasi 2025), OJK–LPS–BPS (SNLIK 2024–2026), APJII 2026, Google Trends, IASC & GASA 2026†.
            </p>
          </div>

          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-stone-300">
              Navigasi Modul
            </p>
            <div className="mt-3 grid grid-cols-2 gap-2 text-sm text-stone-400">
              <Link to="/" className="hover:text-white">Beranda Narasi</Link>
              <Link to="/peta" className="hover:text-white">Peta 38 Provinsi</Link>
              <Link to="/ancaman" className="hover:text-white">Ancaman AI (RQ3)</Link>
              <Link to="/proyeksi" className="hover:text-white">Proyeksi 2045</Link>
              <Link to="/solusi" className="hover:text-white">Solusi KASIH</Link>
              <Link to="/metodologi" className="hover:text-white">SWOT & Q&A Juri</Link>
            </div>
          </div>
        </div>

        <div className="mt-10 border-t border-white/10 pt-6 text-center text-xs text-stone-500">
          Lansia sudah melangkah ke dunia digital—saatnya perlindungan datang secepat aksesnya.
        </div>
      </div>
    </footer>
  );
};
