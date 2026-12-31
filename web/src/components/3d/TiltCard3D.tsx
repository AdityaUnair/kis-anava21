import React, { useState } from 'react';

interface TiltCard3DProps {
  children: React.ReactNode;
  className?: string;
}

export const TiltCard3D: React.FC<TiltCard3DProps> = ({ children, className = '' }) => {
  const [transform, setTransform] = useState('rotateX(0deg) rotateY(0deg) scale3d(1,1,1)');
  const [glow, setGlow] = useState({ x: 50, y: 50, opacity: 0 });

  const handleMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    const px = (x / rect.width) * 100;
    const py = (y / rect.height) * 100;
    const rotY = ((x - rect.width / 2) / rect.width) * 10;
    const rotX = -((y - rect.height / 2) / rect.height) * 10;
    setTransform(`rotateX(${rotX.toFixed(2)}deg) rotateY(${rotY.toFixed(2)}deg) scale3d(1.015,1.015,1.015)`);
    setGlow({ x: px, y: py, opacity: 1 });
  };

  const handleLeave = () => {
    setTransform('rotateX(0deg) rotateY(0deg) scale3d(1,1,1)');
    setGlow((g) => ({ ...g, opacity: 0 }));
  };

  return (
    <div className="perspective-1200">
      <div
        onMouseMove={handleMove}
        onMouseLeave={handleLeave}
        style={{ transform, transition: 'transform 220ms cubic-bezier(0.22, 1, 0.36, 1)' }}
        className={`preserve-3d relative overflow-hidden rounded-2xl ${className}`}
      >
        <div
          className="pointer-events-none absolute inset-0 transition-opacity duration-300"
          style={{
            opacity: glow.opacity,
            background: `radial-gradient(360px circle at ${glow.x}% ${glow.y}%, rgba(200, 90, 58, 0.14), transparent 60%)`,
          }}
        />
        {children}
      </div>
    </div>
  );
};
