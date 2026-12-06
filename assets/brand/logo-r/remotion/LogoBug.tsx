// Logo góc màn hình (bug) cho video Raumzeugen. Bản minh hoạ, CHƯA gắn vào core/remotion (MrBeast quyết sau).
// Ảnh: assets/brand/logo-r/raumzeugen-r-bug-256.png (trắng một màu, bóng mềm sẵn).
import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export type HideRange = {start: number; end: number}; // giây; ví dụ: đoạn mở đầu, cảnh full chữ, nguồn, end screen

export type LogoBugProps = {
  src?: string;          // file trong public/
  size?: number;         // cạnh ảnh bug (px ở 1080p); phần chữ R chiếm ~84% => R cao ~ 0,84*size
  right?: number;        // lề phải (px ở 1080p)
  top?: number;          // lề trên (px ở 1080p)
  opacity?: number;      // độ đậm khi hiện
  startAt?: number;      // giây bắt đầu hiện (sau hook mở đầu)
  endAt?: number;        // giây tắt hẳn (trước end screen)
  hide?: HideRange[];    // các đoạn ẩn
  fade?: number;         // giây mờ vào/ra
};

const vis = (t: number, a: number, b: number, f: number) =>
  interpolate(t, [a - f, a, b, b + f], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

export const LogoBug: React.FC<LogoBugProps> = ({
  src = 'raumzeugen-r-bug-256.png', size = 88, right = 52, top = 44, opacity = 0.72,
  startAt = 0, endAt = 1e6, hide = [], fade = 0.5,
}) => {
  const frame = useCurrentFrame();
  const {fps, height} = useVideoConfig();
  const t = frame / fps;
  const k = height / 1080; // tỉ lệ theo độ phân giải
  let v = vis(t, startAt + fade, endAt, fade);
  for (const h of hide) {
    // ẩn trong [start, end], mờ ra/vào quanh mép
    const inside = interpolate(t, [h.start - fade, h.start, h.end, h.end + fade], [0, 1, 1, 0], {
      extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
    });
    v *= 1 - inside;
  }
  if (v <= 0.001) return null;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <Img src={staticFile(src)} style={{
        position: 'absolute', right: right * k, top: top * k, width: size * k, height: size * k,
        opacity: opacity * v,
      }} />
    </AbsoluteFill>
  );
};
