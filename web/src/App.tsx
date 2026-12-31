import React, { useEffect, useState } from 'react';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import { Navbar } from '@/components/Navbar';
import { Footer } from '@/components/Footer';
import { HomePage } from '@/pages/HomePage';
import { MapPage } from '@/pages/MapPage';
import { ThreatPage } from '@/pages/ThreatPage';
import { ForecastPage } from '@/pages/ForecastPage';
import { SolutionPage } from '@/pages/SolutionPage';
import { MethodologyPage } from '@/pages/MethodologyPage';

export function App() {
  const [isDark, setIsDark] = useState(true);

  useEffect(() => {
    const root = document.documentElement;
    if (isDark) {
      root.classList.add('dark');
      root.classList.remove('light');
      document.body.className = 'bg-senja-950 text-stone-100 antialiased selection:bg-terracotta-500/30 selection:text-white';
    } else {
      root.classList.remove('dark');
      root.classList.add('light');
      document.body.className = 'bg-senja-50 text-stone-900 antialiased selection:bg-terracotta-500/20';
    }
  }, [isDark]);

  return (
    <BrowserRouter>
      <div className="flex min-h-screen flex-col">
        <Navbar isDark={isDark} onToggleTheme={() => setIsDark((d) => !d)} />
        <main className="flex-1">
          <Routes>
            <Route path="/" element={<HomePage isDark={isDark} />} />
            <Route path="/peta" element={<MapPage isDark={isDark} />} />
            <Route path="/ancaman" element={<ThreatPage />} />
            <Route path="/proyeksi" element={<ForecastPage />} />
            <Route path="/solusi" element={<SolutionPage />} />
            <Route path="/metodologi" element={<MethodologyPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  );
}

export default App;
