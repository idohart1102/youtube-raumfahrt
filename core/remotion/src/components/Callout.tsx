// [optin:file] Chú thích kỹ thuật (v5.9, Sếp duyệt 2026-12-09, từ E008 cờ Episode.cards59) kiểu phim tài liệu (thay vòng tròn nét đứt + chữ đè vật):
//  - Callout: điểm neo (chấm + vòng mảnh) trên chi tiết, đường dẫn gập một lần (đoạn chéo 45° rồi đoạn ngang) kéo ra vùng trống,
//    hộp nhãn nền tối mờ có vạch nhấn xanh băng ở cạnh đường dẫn chạm vào. Chữ Mono in hoa, không bo góc, không phát sáng, không mũi tên.
//  - CornerBracket: khung 4 góc (chữ L) ôm chi tiết, thay vòng nét đứt; tâm ngắm "+" mảnh tùy chọn.
// Mọi nét có viền tối bên dưới để đọc được trên vỏ tàu trắng và trên nền tối. Hộp nhãn và đoạn ngang KHÔNG được chạm vật (máy kiểm
// bằng mặt nạ alpha của lớp PNG hoặc vùng cấm `keepout` khai cho ảnh nền: research/visual-v59-proto/src/check_overlap.py).
import React from 'react';
import {Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, clamp, ease, toFrame} from '../theme';
import type {Bracket59, Callout59} from '../types';
import {V59} from './V59';

export type CalloutSpec = {
  ax: number; ay: number; // điểm neo (px khung 1920x1080)
  ex: number; ey: number; // điểm gập (cuối đoạn chéo 45°)
  lx: number; // mép hộp nhãn nơi đoạn ngang chạm (hộp nằm phải nếu lx > ex, trái nếu lx < ex)
  text: string; sub?: string;
  from?: number; // khung bắt đầu (trong cảnh)
  to?: number; // khung tắt (trong cảnh), mờ ra 8 khung; bỏ trống = hiện tới hết cảnh
  noAnchor?: boolean; // neo ở góc khung 4 góc thì không vẽ chấm
  tone?: 'info' | 'danger';
};

const Under: React.FC<{d: string; w: number}> = ({d, w}) => (
  <path d={d} stroke="rgba(5,8,15,0.6)" strokeWidth={w} fill="none" strokeLinecap="square" strokeLinejoin="miter" />
);

// Dữ liệu episode.json (mốc at/until giây tuyệt đối) → khung trong cảnh (startFrame = khung đầu cảnh)
export const CalloutAt: React.FC<{c: Callout59; startFrame: number}> = ({c, startFrame}) => {
  const {fps} = useVideoConfig();
  const fr = (s?: number) => (s == null ? undefined : toFrame(s, fps) - startFrame);
  return <Callout c={{...c, from: fr(c.at) ?? 0, to: fr(c.until)}} />;
};

export const BracketAt: React.FC<{b: Bracket59; startFrame: number}> = ({b, startFrame}) => {
  const {fps} = useVideoConfig();
  return <CornerBracket b={{...b, from: b.at == null ? 0 : toFrame(b.at, fps) - startFrame}} />;
};

// Khung & chú thích kỹ thuật v5.9 cho cảnh ngoài `illus`: bọc trong <Sequence> theo khung tương đối của cảnh
// để useCurrentFrame() khớp với startFrame (tránh callout có `until` bị kOut <= 0 hoặc bật sớm đầu cảnh).
export const SceneCallouts59: React.FC<{
  sceneId: string;
  sceneStart: number;
  sceneEnd: number;
  endF: number;
  brackets?: Bracket59[];
  callouts?: Callout59[];
}> = ({sceneId, sceneStart, sceneEnd, endF, brackets, callouts}) => {
  const {fps} = useVideoConfig();
  if (!(brackets?.length || callouts?.length)) return null;
  const a = toFrame(sceneStart, fps);
  const b = Math.min(toFrame(sceneEnd, fps), endF);
  if (b <= a) return null;
  return (
    <Sequence key={`sc59-${sceneId}`} from={a} durationInFrames={Math.max(1, b - a)} name={`Callouts59 ${sceneId}`}>
      {(brackets ?? []).map((br, i) => <BracketAt key={`sb${i}`} b={br} startFrame={a} />)}
      {(callouts ?? []).map((co, i) => <CalloutAt key={`sc${i}`} c={co} startFrame={a} />)}
    </Sequence>
  );
};

export const Callout: React.FC<{c: CalloutSpec}> = ({c}) => {
  const fr = useCurrentFrame();
  const f = fr - (c.from ?? 0);
  const kOut = c.to != null ? interpolate(fr, [c.to - 8, c.to], [1, 0], clamp) : 1;
  const K = V59.callout;
  const col = c.tone === 'danger' ? C.red : C.ice;
  const kDot = ease(interpolate(f, [0, 8], [0, 1], clamp));
  const kLine = ease(interpolate(f, [5, 17], [0, 1], clamp));
  const kBox = ease(interpolate(f, [14, 24], [0, 1], clamp));
  const right = c.lx >= c.ex;
  const d = `M${c.ax},${c.ay} L${c.ex},${c.ey} L${c.lx},${c.ey}`;
  const boxH = c.sub ? K.font * 1.1 + K.sub * 1.3 + K.padY * 2 + 4 : K.font * 1.1 + K.padY * 2;
  if (kOut <= 0) return null;
  return (
    <div style={{position: 'absolute', inset: 0, opacity: kOut}}>
      <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: '100%', height: '100%', overflow: 'visible'}}>
        <g opacity={kLine}>
          <Under d={d} w={K.under} />
          <path d={d} pathLength={1} strokeDasharray="1" strokeDashoffset={1 - kLine} stroke={col} strokeWidth={K.stroke} fill="none"
            strokeLinecap="square" strokeLinejoin="miter" />
        </g>
        {c.noAnchor ? null : (
          <g opacity={kDot}>
            <circle cx={c.ax} cy={c.ay} r={K.ring + 2} fill="none" stroke="rgba(5,8,15,0.55)" strokeWidth={5} />
            <circle cx={c.ax} cy={c.ay} r={K.ring * (0.6 + 0.4 * kDot)} fill="none" stroke={col} strokeWidth={1.5} opacity={0.75} />
            <circle cx={c.ax} cy={c.ay} r={K.dot + 2} fill="rgba(5,8,15,0.7)" />
            <circle cx={c.ax} cy={c.ay} r={K.dot} fill={col} />
          </g>
        )}
      </svg>
      <div
        style={{
          position: 'absolute',
          top: c.ey - boxH / 2,
          ...(right ? {left: c.lx} : {right: 1920 - c.lx}),
          opacity: kBox,
          transform: `translateX(${(right ? -1 : 1) * 10 * (1 - kBox)}px)`,
          background: 'rgba(5,8,15,0.68)',
          backdropFilter: 'blur(8px)',
          [right ? 'borderLeft' : 'borderRight']: `${K.accent}px solid ${col}`,
          padding: `${K.padY}px ${K.padX}px`,
          boxSizing: 'border-box',
          height: boxH,
          whiteSpace: 'nowrap',
          textAlign: right ? 'left' : 'right',
        }}
      >
        <div style={{fontFamily: FONT.mono, fontWeight: 500, fontSize: K.font, lineHeight: 1.1, letterSpacing: 2.5, color: C.white, textTransform: 'uppercase'}}>
          {c.text}
        </div>
        {c.sub ? (
          <div style={{fontFamily: FONT.mono, fontWeight: 400, fontSize: K.sub, lineHeight: 1.3, letterSpacing: 0.6, color: col, marginTop: 4}}>{c.sub}</div>
        ) : null}
      </div>
    </div>
  );
};

export type BracketSpec = {x: number; y: number; w: number; h: number; from?: number; cross?: boolean; tone?: 'info' | 'danger'};

export const CornerBracket: React.FC<{b: BracketSpec}> = ({b}) => {
  const f = useCurrentFrame() - (b.from ?? 0);
  const K = V59.bracket;
  const col = b.tone === 'danger' ? C.red : C.ice;
  const k = ease(interpolate(f, [0, 11], [0, 1], clamp));
  const s = 1.12 - 0.12 * k; // khép từ ngoài vào
  const cx = b.x + b.w / 2;
  const cy = b.y + b.h / 2;
  const w = b.w * s;
  const h = b.h * s;
  const x0 = cx - w / 2, y0 = cy - h / 2, x1 = cx + w / 2, y1 = cy + h / 2;
  const a = Math.max(K.armMin, Math.min(K.armMax, K.armK * Math.min(b.w, b.h)));
  const d = [
    `M${x0},${y0 + a} L${x0},${y0} L${x0 + a},${y0}`,
    `M${x1 - a},${y0} L${x1},${y0} L${x1},${y0 + a}`,
    `M${x1},${y1 - a} L${x1},${y1} L${x1 - a},${y1}`,
    `M${x0 + a},${y1} L${x0},${y1} L${x0},${y1 - a}`,
  ].join(' ');
  const t = 9;
  const cross = `M${cx - t},${cy} L${cx + t},${cy} M${cx},${cy - t} L${cx},${cy + t}`;
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: k}}>
      <Under d={d} w={K.under} />
      <path d={d} stroke={col} strokeWidth={K.stroke} fill="none" strokeLinecap="square" strokeLinejoin="miter" />
      {b.cross ? (
        <>
          <Under d={cross} w={5} />
          <path d={cross} stroke={col} strokeWidth={1.5} fill="none" opacity={0.85} />
        </>
      ) : null}
    </svg>
  );
};
