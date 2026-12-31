import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Compass, Menu, Moon, Sun, X } from 'lucide-react';

const LINKS = [
  { to: '/', label: 'Beranda' },
  { to: '/peta', label: 'Peta & Tipologi' },
  { to: '/ancaman', label: 'Ancaman AI' },
  { to: '/proyeksi', label: 'Proyeksi 2045' },
  { to: '/solusi', label: 'Solusi KASIH' },
  { to: '/metodologi', label: 'Metodologi & SWOT' },
];

export const Navbar: React.FC<{ isDark: boolean; onToggleTheme: () => void }> = ({ isDark, onToggleTheme }) => {
  const { pathname } = useLocation();
  const [open, setOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 border-b border-white/10 bg-senja-950/80 backdrop-blur-xl dark:bg-senja-950/80 light:border-stone-200 light:bg-senja-50/85">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3 sm:px-6">
        <Link to="/" className="flex items-center gap-2.5 font-semibold tracking-tight">
          <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-terracotta-500/15 text-terracotta-500 ring-1 ring-terracotta-500/30">
            <Compass className="h-5 w-5" />
          </span>
          <span className="text-sm sm:text-base">
            IRIS MANOVA <span className="font-mono text-xs text-terracotta-500">· ANAVA #21</span>
          </span>
        </Link>

        <nav className="hidden items-center gap-1 lg:flex" aria-label="Navigasi utama">
          {LINKS.map((l) => {
            const active = pathname === l.to;
            return (
              <Link
                key={l.to}
                to={l.to}
                className={`rounded-lg px-3 py-1.5 text-sm transition ${
                  active
                    ? 'bg-terracotta-500/15 font-semibold text-terracotta-500'
                    : 'text-stone-400 hover:bg-white/5 hover:text-stone-100'
                }`}
              >
                {l.label}
              </Link>
            );
          })}
        </nav>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={onToggleTheme}
            aria-label="Ubah tema"
            className="flex h-9 w-9 items-center justify-center rounded-lg border border-white/10 text-stone-300 transition hover:bg-white/10"
          >
            {isDark ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4 text-stone-700" />}
          </button>

          <Link
            to="/solusi"
            className="hidden rounded-lg bg-terracotta-500 px-3.5 py-2 text-xs font-semibold text-white transition hover:bg-terracotta-600 sm:inline-flex"
          >
            Kartu KASIH
          </Link>

          <button
            type="button"
            onClick={() => setOpen((o) => !o)}
            className="flex h-9 w-9 items-center justify-center rounded-lg border border-white/10 lg:hidden"
            aria-label="Menu"
          >
            {open ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
          </button>
        </div>
      </div>

      {open && (
        <nav className="border-t border-white/10 px-4 py-3 lg:hidden">
          <div className="flex flex-col gap-1">
            {LINKS.map((l) => (
              <Link
                key={l.to}
                to={l.to}
                onClick={() => setOpen(false)}
                className={`rounded-lg px-3 py-2 text-sm ${
                  pathname === l.to ? 'bg-terracotta-500/15 font-semibold text-terracotta-500' : 'text-stone-300'
                }`}
              >
                {l.label}
              </Link>
            ))}
          </div>
        </nav>
      )}
    </header>
  );
};
