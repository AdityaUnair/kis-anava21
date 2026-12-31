import React, { useEffect, useRef } from 'react';
import createGlobe, { type COBEOptions } from 'cobe';
import { GLOBE_MARKERS_38, TYPOLOGY_META } from '@/data/anavaData';

export const NusantaraGlobe3D: React.FC<{ isDark?: boolean }> = ({ isDark = true }) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const pointer = useRef<number | null>(null);
  const phiRef = useRef(1.92);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    let width = canvas.clientWidth || 460;
    let frame = 0;

    const markers = GLOBE_MARKERS_38.map((p) => {
      const hex = TYPOLOGY_META[p.typology].color;
      const r = parseInt(hex.slice(1, 3), 16) / 255;
      const g = parseInt(hex.slice(3, 5), 16) / 255;
      const b = parseInt(hex.slice(5, 7), 16) / 255;
      return {
        location: [p.lat, p.lon] as [number, number],
        size: p.isTop8 ? 0.065 : 0.032,
        color: [r, g, b] as [number, number, number],
      };
    });

    const globe = createGlobe(canvas, {
      devicePixelRatio: Math.min(window.devicePixelRatio || 1, 2),
      width: width * 2,
      height: width * 2,
      phi: 1.92,
      theta: -0.06,
      dark: isDark ? 1 : 0,
      diffuse: 1.35,
      mapSamples: 16000,
      mapBrightness: isDark ? 4.2 : 6,
      baseColor: isDark ? [0.11, 0.14, 0.2] : [0.89, 0.88, 0.85],
      markerColor: [0.78, 0.35, 0.23],
      glowColor: isDark ? [0.16, 0.12, 0.14] : [0.96, 0.94, 0.91],
      markers,
    } as COBEOptions);

    const resize = new ResizeObserver(() => {
      width = canvas.clientWidth || 460;
    });
    resize.observe(canvas);

    let lastTime = 0;
    const render = (time: number) => {
      const dt = Math.min((time - lastTime) / 1000, 0.05);
      lastTime = time;
      if (pointer.current === null && !document.hidden) {
        phiRef.current += 0.12 * dt;
      }
      globe.update({ phi: phiRef.current, width: width * 2, height: width * 2 });
      frame = requestAnimationFrame(render);
    };
    frame = requestAnimationFrame(render);

    return () => {
      cancelAnimationFrame(frame);
      resize.disconnect();
      globe.destroy();
    };
  }, [isDark]);

  return (
    <div className="relative mx-auto aspect-square w-full max-w-[460px] select-none">
      <div className="pointer-events-none absolute inset-6 rounded-full bg-terracotta-500/15 blur-3xl" />
      <canvas
        ref={canvasRef}
        role="img"
        aria-label="Globe 3D interaktif 38 provinsi Indonesia berdasarkan tipologi kerentanan lansia"
        onPointerDown={(e) => {
          pointer.current = e.clientX;
          e.currentTarget.setPointerCapture(e.pointerId);
        }}
        onPointerMove={(e) => {
          if (pointer.current === null) return;
          phiRef.current += (e.clientX - pointer.current) / 220;
          pointer.current = e.clientX;
        }}
        onPointerUp={() => {
          pointer.current = null;
        }}
        onPointerCancel={() => {
          pointer.current = null;
        }}
        onLostPointerCapture={() => {
          pointer.current = null;
        }}
        style={{ touchAction: 'pan-y' }}
        className="h-full w-full cursor-grab active:cursor-grabbing"
      />
    </div>
  );
};
