// Logo góc màn hình (bug) của kênh. Sếp chốt 2026-12-06: mọi tập từ E002 có logo R 3 màu góc phải trên, đậm 85%.
// Thông số ảnh, cỡ, lề, độ đậm nằm ở bộ áo (skins.ts, ô logo); bộ áo không có logo thì không vẽ.
// Lúc hiện/ẩn do máy tính sẵn (core/scripts/logo.py) vào episode.json "logo": {start, end, hide}; ở đây chỉ vẽ.
// Không động trong lúc kể: chỉ mờ vào/ra. Phương án: research/brand/logo-r/on-video.md.
// Mọi dòng chạm tới logo ở file khác mang dấu [logo] để chữ ký cổng chương bỏ qua lớp này (render.py code_sha).
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export type LogoSkin = {src: string; size: number; right: number; top: number; opacity: number; fade: number};
export type LogoPlan = {start: number; end: number; hide: [number, number][]; boost?: [number, number][]};

// cảnh có góc phải trên sáng (logo.py đo): thêm quầng tối quanh logo để đủ tương phản, không đổi cỡ, màu, độ đậm
const HALO = 'drop-shadow(0 0 3px rgba(5,8,15,0.95)) drop-shadow(0 0 9px rgba(5,8,15,0.8))';

const ramp = (t: number, a: number, b: number) => Math.min(1, Math.max(0, (t - a) / (b - a)));

// độ hiện 0..1 tại giây t: vào trong [start, start+fade], ra trong [end-fade, end]; mỗi đoạn ẩn tắt hẳn từ mép đầu tới mép cuối
export const logoVis = (t: number, p: LogoPlan, fade: number) => {
  let v = Math.min(ramp(t, p.start, p.start + fade), 1 - ramp(t, p.end - fade, p.end));
  for (const [a, b] of p.hide) {
    if (t >= a && t <= b) return 0;
    if (t < a) v = Math.min(v, 1 - ramp(t, a - fade, a));
    else v = Math.min(v, ramp(t, b, b + fade));
  }
  return Math.max(0, v);
};

export const LogoBug: React.FC<{plan: LogoPlan; cfg: LogoSkin}> = ({plan, cfg}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const v = logoVis(t, plan, cfg.fade);
  const boost = (plan.boost ?? []).some(([a, b]) => t >= a && t < b);
  if (v <= 0.001) return null;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <Img
        src={staticFile(cfg.src)}
        style={{position: 'absolute', right: cfg.right, top: cfg.top, width: cfg.size, height: cfg.size, opacity: cfg.opacity * v, filter: boost ? HALO : undefined}}
      />
    </AbsoluteFill>
  );
};
