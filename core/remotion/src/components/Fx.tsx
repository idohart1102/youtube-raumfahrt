// Lớp phủ chung: hạt phim và viền tối.
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';

// Hạt phim: nhiễu SVG, đổi mẫu theo khung (frame % 12) nên render từng đoạn vẫn giống render liền.
export const Grain: React.FC<{opacity: number; seed?: number}> = ({opacity, seed}) => {
  const frame = useCurrentFrame();
  // mầm hạt theo khung TƯƠNG ĐỐI trong cảnh (Episode truyền vào): cảnh dời thời gian vẫn ra đúng hình cũ, cache theo cảnh dùng lại được
  if (opacity <= 0) return null;
  return (
    <AbsoluteFill style={{opacity, mixBlendMode: 'overlay', pointerEvents: 'none'}}>
      <svg width="100%" height="100%">
        <filter id="rz-grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={(seed ?? frame) % 12} />
        </filter>
        <rect width="100%" height="100%" filter="url(#rz-grain)" />
      </svg>
    </AbsoluteFill>
  );
};

export const Vignette: React.FC<{k?: number; inner?: number}> = ({k = 0.55, inner = 55}) => (
  <AbsoluteFill
    style={{background: `radial-gradient(ellipse at center, rgba(0,0,0,0) ${inner}%, rgba(0,0,0,${k}) 100%)`, pointerEvents: 'none'}}
  />
);

// Độ mờ vào/ra cho lớp chữ: d = số khung của lớp, a/b = số khung mờ vào/ra
export const useFade = (d: number, a = 9, b = 9) => {
  const frame = useCurrentFrame();
  if (d <= 1) return 1;
  const fa = Math.max(1, Math.min(a, Math.floor(d / 2)));
  const fb = Math.max(1, Math.min(b, Math.floor(d / 2)));
  return interpolate(frame, [0, fa, d - fb, d], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};
