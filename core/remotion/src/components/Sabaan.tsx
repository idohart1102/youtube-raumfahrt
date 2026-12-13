// Sa bàn giải thích (craft-playbook.md B.3): lưới xanh băng mờ trên nền tối, mô hình 3D kỹ thuật có màu vật liệu chuẩn (từ E011+; chỉ giữ đất sét trắng cho khối trừu tượng),
// khung nét đứt chỉ hình dạng, dấu X đỏ cho chỗ "không được". Mốc 'at' là giây tuyệt đối trong tập.
import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {SabaanItem, SabaanMark, Scene} from '../types';
import {C, FONT, clamp, ease, toFrame} from '../theme';
import {Vignette} from './Fx';

const GRID = 'rgba(143,211,255,0.09)';

const Item: React.FC<{it: SabaanItem; startFrame: number}> = ({it, startFrame}) => {
  const frame = useCurrentFrame();
  const {fps, width: W, height: H} = useVideoConfig();
  const a = toFrame(it.at, fps) - startFrame;
  if (frame < a) return null;
  const s = spring({frame: frame - a, fps, config: {damping: 15}});
  let x = it.x;
  let y = it.y;
  if (it.moveTo) {
    const m0 = toFrame(it.moveTo.at, fps) - startFrame;
    const m1 = m0 + Math.max(1, toFrame(it.moveTo.dur, fps));
    const k = ease(interpolate(frame, [m0, m1], [0, 1], clamp));
    x = it.x + (it.moveTo.x - it.x) * k;
    y = it.y + (it.moveTo.y - it.y) * k;
  }
  const w = it.w * W;
  return (
    <div
      style={{
        position: 'absolute',
        left: x * W,
        top: y * H,
        width: w,
        opacity: Math.min(1, s * 1.4),
        transform: `translate(-50%, -50%) translateY(${(1 - s) * 80}px) scale(${0.92 + 0.08 * s})`,
      }}
    >
      <Img src={staticFile(it.src)} style={{width: '100%', display: 'block'}} />
      {it.label ? (
        <div
          style={{
            position: 'absolute',
            top: '100%',
            left: '50%',
            transform: 'translateX(-50%)',
            marginTop: 14,
            whiteSpace: 'nowrap',
            fontFamily: FONT.mono,
            fontWeight: 500,
            fontSize: 30,
            letterSpacing: 3,
            color: C.ice,
            textTransform: 'uppercase',
          }}
        >
          {it.label}
        </div>
      ) : null}
    </div>
  );
};

const Mark: React.FC<{m: SabaanMark; startFrame: number}> = ({m, startFrame}) => {
  const frame = useCurrentFrame();
  const {fps, width: W, height: H} = useVideoConfig();
  const a = toFrame(m.at, fps) - startFrame;
  if (frame < a) return null;
  const color = (m.color ?? (m.type === 'cross' ? 'red' : 'ice')) === 'red' ? C.red : C.ice;
  const cx = m.x * W;
  const cy = m.y * H;
  const w = (m.w ?? (m.type === 'dashed-rect' ? 0.2 : 0.07)) * W;
  const h = m.h != null ? m.h * H : w; // không có h: hình vuông theo px
  const draw = ease(interpolate(frame, [a, a + 12], [0, 1], clamp));
  if (m.type === 'cross') {
    const pop = interpolate(frame, [a, a + 6], [1.35, 1], clamp);
    const o = interpolate(frame, [a, a + 4], [0, 1], clamp);
    const r = w / 2;
    return (
      <g transform={`translate(${cx},${cy}) scale(${pop})`} stroke={color} strokeWidth={16} strokeLinecap="round" opacity={o}>
        <line x1={-r} y1={-r} x2={r} y2={r} />
        <line x1={r} y1={-r} x2={-r} y2={r} />
      </g>
    );
  }
  if (m.type === 'ring') {
    const r = w / 2;
    const len = 2 * Math.PI * r;
    return (
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={color} strokeWidth={6}
        strokeDasharray={len} strokeDashoffset={len * (1 - draw)} transform={`rotate(-90 ${cx} ${cy})`} />
    );
  }
  if (m.type === 'dashed-rect') {
    return (
      <rect x={cx - w / 2} y={cy - h / 2} width={w} height={h} fill="none" stroke={color} strokeWidth={5}
        strokeDasharray="18 12" opacity={draw} />
    );
  }
  // arrow: từ (x,y) tới to
  const tx = (m.to?.x ?? m.x + 0.1) * W;
  const ty = (m.to?.y ?? m.y) * H;
  const ex = cx + (tx - cx) * draw;
  const ey = cy + (ty - cy) * draw;
  const ang = Math.atan2(ty - cy, tx - cx);
  const hl = 30;
  const p1 = `${ex - hl * Math.cos(ang - 0.45)},${ey - hl * Math.sin(ang - 0.45)}`;
  const p2 = `${ex - hl * Math.cos(ang + 0.45)},${ey - hl * Math.sin(ang + 0.45)}`;
  return (
    <g stroke={color} strokeWidth={6} strokeLinecap="round" fill="none">
      <line x1={cx} y1={cy} x2={ex} y2={ey} />
      {draw > 0.05 ? <polyline points={`${p1} ${ex},${ey} ${p2}`} strokeLinejoin="round" /> : null}
    </g>
  );
};

export const Sabaan: React.FC<{scene: Scene; d: number; startFrame: number}> = ({scene, d, startFrame}) => {
  const frame = useCurrentFrame();
  const {width: W, height: H} = useVideoConfig();
  const cam = interpolate(frame, [0, Math.max(1, d)], [1.0, 1.07], clamp);
  const items = scene.sabaan?.items ?? [];
  const marks = scene.sabaan?.marks ?? [];
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
      <AbsoluteFill
        style={{
          transform: `scale(${cam})`,
          backgroundImage: `linear-gradient(${GRID} 1px, transparent 1px), linear-gradient(90deg, ${GRID} 1px, transparent 1px)`,
          backgroundSize: '64px 64px',
          backgroundPosition: 'center',
        }}
      />
      <AbsoluteFill style={{transform: `scale(${cam})`}}>
        {items.map((it, i) => (
          <Item key={i} it={it} startFrame={startFrame} />
        ))}
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
          {marks.map((m, i) => (
            <Mark key={i} m={m} startFrame={startFrame} />
          ))}
        </svg>
      </AbsoluteFill>
      <Vignette k={0.7} />
    </AbsoluteFill>
  );
};
