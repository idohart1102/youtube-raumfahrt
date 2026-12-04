// Apollo 13 test (dưới 60 giây). Một composition, ba bản qua props:
//   A: tư liệu + ảnh, nhạc phủ kín dưới giọng, không SFX, không sa bàn
//   B: tư liệu + sa bàn + SFX + nhạc tự hạ theo giọng, tắt khi có tiếng gốc và trước cú lật
//   C: như B nhưng không nhạc
//   B2: như B nhưng không ảnh AI; chỗ giải thích dùng sơ đồ gốc của NASA (Sếp chốt 2026-12-04)
// Mọi mốc thời gian lấy từ timeline.json (prep.py tính theo mốc từng từ của giọng đọc).
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import TL from './timeline.json';

export type Variant = 'A' | 'B' | 'C' | 'B2';
export type Props = {variant: Variant; music?: string; musicGainDb?: number};

export const FPS = TL.fps;
export const TOTAL = Math.round(TL.end * FPS);
const f = (s: number) => Math.round(s * FPS);

const C = {bg: '#05080f', ice: '#8fd3ff', red: '#ff5a4f', white: '#e9eef5'};
const SANS = '"Avenir Next", "Helvetica Neue", Arial, sans-serif';
const MONO = 'Menlo, "SF Mono", monospace';
const db = (x: number) => Math.pow(10, x / 20);

// ---------- hình ----------
const Grain: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{opacity: 0.07, mixBlendMode: 'overlay', pointerEvents: 'none'}}>
      <svg width="100%" height="100%">
        <filter id="g">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={frame % 12} />
        </filter>
        <rect width="100%" height="100%" filter="url(#g)" />
      </svg>
    </AbsoluteFill>
  );
};

const Vignette: React.FC<{k?: number}> = ({k = 0.55}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,${k}) 100%)`}} />
);

const Label: React.FC<{text: string; corner?: 'bl' | 'br' | 'tl'}> = ({text, corner = 'bl'}) => {
  const pos: React.CSSProperties =
    corner === 'bl' ? {left: 64, bottom: 56} : corner === 'br' ? {right: 64, bottom: 56} : {left: 64, top: 52};
  return (
    <div style={{position: 'absolute', ...pos, fontFamily: MONO, fontSize: 24, color: C.white, opacity: 0.85,
      background: 'rgba(5,8,15,0.55)', padding: '6px 12px', letterSpacing: 1}}>
      {text}
    </div>
  );
};

const Clip: React.FC<{id: string; d: number}> = ({id, d}) => {
  const frame = useCurrentFrame();
  const sc = interpolate(frame, [0, d], [1.03, 1.09]);
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <OffthreadVideo src={staticFile(`clips/${id}.mp4`)} muted
        style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc})`, filter: 'saturate(0.9) contrast(1.04)'}} />
      <Vignette />
    </AbsoluteFill>
  );
};

const Still: React.FC<{id: string; d: number}> = ({id, d}) => {
  const frame = useCurrentFrame();
  const sc = interpolate(frame, [0, d], [1.04, 1.14]);
  const x = interpolate(frame, [0, d], [0, -18]);
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={staticFile(`img/${id}.jpg`)}
        style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc}) translateX(${x}px)`, filter: 'contrast(1.03)'}} />
      <Vignette />
    </AbsoluteFill>
  );
};

// Sơ đồ/tài liệu gốc: đặt nguyên tờ trên nền tối (không cắt), máy đẩy chậm, có thể đẩy vào một điểm
const Doc: React.FC<{id: string; d: number}> = ({id, d}) => {
  const frame = useCurrentFrame();
  const F = (TL as unknown as {docFocus: Record<string, {at: number; x: number; y: number; scale: number}>}).docFocus[id];
  let sc = interpolate(frame, [0, d], [1.0, 1.06]);
  let ox = 0, oy = 0;
  if (F) {
    const k = interpolate(frame, [f(F.at), f(F.at) + 18], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const e = k * k * (3 - 2 * k);
    sc = sc * (1 + (F.scale - 1) * e);
    ox = (0.5 - F.x) * 100 * e;
    oy = (0.5 - F.y) * 100 * e;
  }
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 1400, height: 880, transform: `scale(${sc}) translate(${ox}%, ${oy}%)`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <Img src={staticFile(`img/${id}.png`)} style={{height: 840, width: 'auto', background: '#f2efe6', padding: 24, boxShadow: '0 20px 60px rgba(0,0,0,0.6)', filter: 'contrast(1.05) sepia(0.12)'}} />
      </div>
      <Vignette k={0.6} />
    </AbsoluteFill>
  );
};

// Sa bàn: lưới xanh băng mờ trên nền tối, vật thể đất sét trắng (ảnh AI), máy quay đẩy chậm
const SaBan: React.FC<{d: number}> = ({d}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const S = TL.sabaan;
  const t = (s: number) => f(s);
  const cam = interpolate(frame, [0, d], [1.0, 1.07]);
  const inCan = spring({frame: frame - t(S.canister), fps, config: {damping: 14}});
  const inSock = spring({frame: frame - t(S.socket), fps, config: {damping: 16}});
  const push = interpolate(frame, [t(S.push), t(S.bump)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const shake = frame > t(S.bump) && frame < t(S.bump) + 8 ? Math.sin(frame * 2.2) * 6 : 0;
  const sq = interpolate(frame, [t(S.square), t(S.square) + 12], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const ro = interpolate(frame, [t(S.socket) + 10, t(S.socket) + 22], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const x = interpolate(frame, [t(S.bump), t(S.bump) + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // hộp lọc rộng 560 px, trượt từ trái sang tới mép tấm có lỗ tròn thì kẹt lại
  const canLeft = interpolate(push, [0, 1], [250, 640]) + shake;
  const grid = 'rgba(143,211,255,0.09)';
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${cam})`,
        backgroundImage: `linear-gradient(${grid} 1px, transparent 1px), linear-gradient(90deg, ${grid} 1px, transparent 1px)`,
        backgroundSize: '64px 64px', backgroundPosition: 'center'}} />
      <AbsoluteFill style={{transform: `scale(${cam})`}}>
        {/* hộp lọc vuông của khoang chỉ huy */}
        <div style={{position: 'absolute', left: canLeft, top: 250 + (1 - inCan) * 600, width: 560, opacity: inCan}}>
          <div style={{position: 'relative', width: 560, height: 542}}>
            <Img src={staticFile('img/ki-canister-square.png')} style={{width: 560}} />
            <div style={{position: 'absolute', left: 50, top: 60, width: 440, height: 450, border: `5px dashed ${C.ice}`, opacity: sq}} />
          </div>
          <div style={{fontFamily: MONO, fontSize: 30, color: C.ice, textAlign: 'center', marginTop: 18, letterSpacing: 3}}>KOMMANDOKAPSEL</div>
        </div>
        {/* lỗ tròn của module Mặt Trăng */}
        <div style={{position: 'absolute', left: 1130 + (1 - inSock) * 900, top: 300, width: 720, opacity: inSock}}>
          <div style={{position: 'relative', width: 720, height: 480}}>
            <Img src={staticFile('img/ki-socket-round-clean.png')} style={{width: 720}} />
            <div style={{position: 'absolute', left: 332 - 112, top: 224 - 112, width: 224, height: 224, borderRadius: '50%', border: `5px dashed ${C.ice}`, opacity: ro}} />
          </div>
          <div style={{fontFamily: MONO, fontSize: 30, color: C.ice, textAlign: 'center', marginTop: 18, letterSpacing: 3}}>MONDFÄHRE</div>
        </div>
        {/* không lắp được */}
        <svg width="1920" height="1080" style={{position: 'absolute', opacity: x}}>
          <g transform="translate(1215,520)" stroke={C.red} strokeWidth="16" strokeLinecap="round">
            <line x1="-60" y1="-60" x2="60" y2="60" />
            <line x1="60" y1="-60" x2="-60" y2="60" />
          </g>
        </svg>
      </AbsoluteFill>
      <Vignette k={0.7} />
    </AbsoluteFill>
  );
};

const OTonSub: React.FC<{sub: string; who: string; d: number}> = ({sub, who, d}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 6, d - 6, d], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 90, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{background: 'rgba(0,0,0,0.6)', padding: '14px 28px', maxWidth: 1500, textAlign: 'center'}}>
        <div style={{fontFamily: SANS, fontSize: 46, color: C.white, fontWeight: 500}}>{sub}</div>
        <div style={{fontFamily: MONO, fontSize: 24, color: C.ice, marginTop: 6}}>{who}</div>
      </div>
    </div>
  );
};

// ---------- tiếng ----------
// Nhạc: B tự hạ theo giọng (dưới giọng khoảng 18 dB, lên lại khi giọng nghỉ trên 1 giây),
// tắt hẳn quanh tiếng gốc và 1 giây trước cú lật. A: mức cố định dưới giọng, chạy suốt.
const musicVolume = (variant: Variant, gainDb: number) => (fr: number) => {
  const s = fr / FPS + TL.music.start;
  const base = db(gainDb);
  if (variant === 'A') return base;
  const M = TL.music;
  const ramp = (edge: number, w = 0.3) => Math.min(1, Math.max(0, Math.abs(s - edge) / w));
  let v = base;
  // giọng nghỉ dài: nâng nhạc lên 6 dB
  const speaking = TL.speech.some(([a, b]) => s >= a - 0.25 && s <= b + 0.6);
  if (!speaking) v = base * db(6);
  // tắt quanh cú lật và khi có tiếng gốc thứ hai
  if (s >= M.cut && s <= M.resume) v *= 0;
  else if (Math.abs(s - M.cut) < 0.3) v *= ramp(M.cut);
  if (s >= M.stop - 0.4) v *= Math.max(0, (M.stop - s) / 0.4);
  return v;
};

export const Apollo13Test: React.FC<Props> = ({variant, music, musicGainDb = -18}) => {
  const frame = useCurrentFrame();
  const shots = (TL.shots as Record<string, typeof TL.shots.B>)[variant];
  const fadeIn = interpolate(frame, [0, 9], [1, 0], {extrapolateRight: 'clamp'});
  const fadeOut = interpolate(frame, [TOTAL - 24, TOTAL], [0, 1], {extrapolateLeft: 'clamp'});
  const useSfx = variant !== 'A';
  const useMusic = variant !== 'C' && !!music;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {shots.map((s, i) => {
        const d = f(s.to) - f(s.from);
        return (
          <Sequence key={i} from={f(s.from)} durationInFrames={d}>
            {s.kind === 'clip' && <Clip id={s.id} d={d} />}
            {s.kind === 'still' && <Still id={s.id} d={d} />}
            {s.kind === 'sabaan' && <SaBan d={d} />}
            {s.kind === 'doc' && <Doc id={s.id} d={d} />}
            {s.label && <Label text={s.label} />}
          </Sequence>
        );
      })}
      <Grain />
      {TL.oton.map((o, i) => (
        <Sequence key={`o${i}`} from={f(o.at)} durationInFrames={f(o.subDur ?? o.dur) + 6}>
          <OTonSub sub={o.sub} who={o.who} d={f(o.subDur ?? o.dur) + 6} />
        </Sequence>
      ))}
      {/* Không đặt chữ ghi AI trên hình (hiến pháp 4.3, Sếp chốt 2026-12-04) */}
      <AbsoluteFill style={{background: '#000', opacity: Math.max(fadeIn, fadeOut)}} />

      {TL.voice.map((v, i) => (
        <Sequence key={`v${i}`} from={f(v.at)}>
          <Audio src={staticFile(v.src)} />
        </Sequence>
      ))}
      {TL.oton.map((o, i) => (
        <Sequence key={`oa${i}`} from={f(o.at)}>
          <Audio src={staticFile(o.src)} volume={0.95} />
        </Sequence>
      ))}
      {useSfx &&
        TL.sfx.filter((x) => variant !== 'B2' || !/whoosh|clunk/.test(x.src)).map((x, i) => (
          <Sequence key={`s${i}`} from={f(x.at)}>
            <Audio src={staticFile(x.src)} volume={x.vol} />
          </Sequence>
        ))}
      {!useSfx && (
        <Sequence from={0}>
          <Audio src={staticFile('audio/static.wav')} volume={0.5} />
        </Sequence>
      )}
      {useMusic && (
        <Sequence from={f(TL.music.start)}>
          <Audio src={staticFile(music!)} volume={musicVolume(variant, musicGainDb)} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};
