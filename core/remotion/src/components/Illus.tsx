// Cảnh minh họa (luồng v3, craft-playbook.md B.4, từ E003): rõ là đồ họa, không giả ảnh/phim thật, không hạt phim.
// Cách a (code): các phần tử SVG trên khung 1920x1080 hiện theo mốc lời (đường vẽ dần, chữ và hình mờ vào).
// Cách b/c (ảnh thật tách nền, vật thể 9router): lớp PNG nền trong suốt, trượt theo độ sâu (parallax).
// Cách d (3D) để đợt 0B. Chiều sâu (luật sa bàn trước 2:00): máy quay nghiêng (camera.tilt) hoặc >= 2 lớp khác depth.
// Mốc 'at' là giây tuyệt đối trong tập (timeline.py quy từ mốc lời).
import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {IllusEl, IllusLayer, Scene} from '../types';
import {C, FONT, clamp, ease, toFrame} from '../theme';
import {BracketAt, CalloutAt} from './Callout'; // [optin]

const GRID = 'rgba(143,211,255,0.07)';
const COLOR: Record<string, string> = {ice: C.ice, red: C.red, white: C.white, dim: 'rgba(233,238,245,0.45)'};
const col = (c?: string) => (c ? COLOR[c] ?? c : C.ice);

const El: React.FC<{el: IllusEl; startFrame: number}> = ({el, startFrame}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = toFrame(el.at ?? 0, fps) - startFrame;
  const k = ease(interpolate(frame, [a, a + Math.max(1, toFrame(el.dur ?? 0.8, fps))], [0, 1], clamp));
  if (frame < a) return null;
  const stroke = col(el.color);
  const common = {stroke, strokeWidth: el.width ?? 3, fill: el.fill ? col(el.fill) : 'none'};
  switch (el.tag) {
    case 'path':
    case 'line': {
      // vẽ dần bằng pathLength chuẩn hóa 1
      const d = el.tag === 'line' ? `M${el.x1},${el.y1} L${el.x2},${el.y2}` : el.d!;
      return <path d={d} pathLength={1} strokeDasharray={el.dashed ? '0.012 0.008' : '1'} strokeDashoffset={el.dashed ? 0 : 1 - k}
        opacity={el.dashed ? k : 1} strokeLinecap="round" {...common} />;
    }
    case 'circle':
      return <circle cx={el.x} cy={el.y} r={(el.r ?? 8) * (el.grow ? k : 1)} opacity={el.grow ? 1 : k} strokeDasharray={el.dashed ? '14 10' : undefined} {...common} />;
    case 'rect':
      return <rect x={el.x} y={el.y} width={el.w} height={el.h} opacity={k} {...common} />;
    case 'text':
      return (
        <text x={el.x} y={el.y} opacity={k} fill={stroke} fontFamily={el.font === 'sans' ? FONT.sans : FONT.mono}
          fontSize={el.size ?? 30} fontWeight={500} letterSpacing={el.font === 'sans' ? 0 : 2} textAnchor={el.anchor ?? 'start'}>
          {el.text}
        </text>
      );
    default:
      return null;
  }
};

const Layer: React.FC<{ly: IllusLayer; k: number}> = ({ly, k}) => {
  const dx = (ly.depth ?? 0) * (ly.pan ?? 40) * (k - 0.5); // lớp gần (depth lớn) trượt nhiều hơn
  return (
    <Img src={staticFile(ly.src)} style={{position: 'absolute', left: `${(ly.x - ly.w / 2) * 100}%`, top: `${(ly.y - (ly.h ?? ly.w) / 2) * 100}%`,
      width: `${ly.w * 100}%`, transform: `translateX(${dx}px) scale(${1 + (ly.depth ?? 0) * 0.04 * k})`}} />
  );
};

export const Illus: React.FC<{scene: Scene; d: number; startFrame: number}> = ({scene, d, startFrame}) => {
  const frame = useCurrentFrame();
  const il = scene.illus!;
  const k = Math.min(1, frame / Math.max(1, d));
  const cf = il.camera?.from ?? {x: 0, y: 0, s: 1, tilt: 0};
  const ct = il.camera?.to ?? cf;
  const e = ease(k);
  const lerp = (a = 0, b = 0) => a + (b - a) * e;
  const s = lerp(cf.s ?? 1, ct.s ?? 1);
  const tilt = lerp(cf.tilt ?? 0, ct.tilt ?? 0);
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden', perspective: 1600}}>
      <AbsoluteFill style={{transform: `rotateX(${tilt}deg) scale(${s}) translate(${lerp(cf.x, ct.x)}px, ${lerp(cf.y, ct.y)}px)`,
        transformOrigin: '50% 60%'}}>
        <AbsoluteFill style={{backgroundImage: `linear-gradient(${GRID} 1px, transparent 1px), linear-gradient(90deg, ${GRID} 1px, transparent 1px)`,
          backgroundSize: '80px 80px'}} />
        {(il.under ?? []).map((ly, i) => <Layer key={`u${i}`} ly={ly} k={k} />) /* [optin] lớp nền dưới SVG (role "bg"): nhãn, mũi tên, quỹ đạo nằm trên */}
        <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: '100%', height: '100%'}}>
          {(il.items ?? []).map((el, i) => <El key={i} el={el} startFrame={startFrame} />)}
        </svg>
        {(il.layers ?? []).map((ly, i) => <Layer key={i} ly={ly} k={k} />)}
        {(il.brackets ?? []).map((b, i) => <BracketAt key={`b${i}`} b={b} startFrame={startFrame} />) /* [optin] v5.9 khung 4 góc */}
        {(il.callouts ?? []).map((c, i) => <CalloutAt key={`c${i}`} c={c} startFrame={startFrame} />) /* [optin] v5.9 chú thích kỹ thuật */}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
