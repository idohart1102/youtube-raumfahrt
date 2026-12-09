// Nhãn nhỏ IBM Plex Mono: chú thích (nhãn thời điểm) góc dưới trái; "Symbolbild" chỉ còn ở E001 (Episode.legacySymbolbild). "KI-Illustration" góc trên phải chỉ còn cho E001
// (Episode.legacyAiLabel); từ E002 không có nhãn báo AI trên hình (hiến pháp 4.8 Điều 3 mục 9).
// Khi có phụ đề tiếng gốc, nhãn dưới trái dời lên góc trên trái để không đụng hộp phụ đề.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C, FONT, SAFE, V59} from '../theme';

const tag: React.CSSProperties = {
  fontFamily: FONT.mono,
  fontWeight: 400,
  fontSize: 24,
  lineHeight: 1.2,
  letterSpacing: 1,
  color: C.white,
  background: 'rgba(5,8,15,0.55)',
  padding: '5px 12px',
  whiteSpace: 'nowrap',
};

export const KiLabel: React.FC = () => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    <div style={{position: 'absolute', right: SAFE.x, top: SAFE.y, ...tag, opacity: 0.7}}>KI-Illustration</div>
  </AbsoluteFill>
);

export const CornerLabels: React.FC<{lines: string[]; top: boolean}> = ({lines, top}) => {
  if (!lines.length) return null;
  const pos: React.CSSProperties = top ? {left: SAFE.x, top: SAFE.y} : {left: SAFE.x, bottom: SAFE.y};
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', ...pos, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 8}}>
        {lines.map((l, i) => (
          <div key={i} style={{...tag, opacity: 1, background: 'rgba(5,8,15,0.72)', textShadow: '0 1px 3px rgba(0,0,0,0.9)'}}>
            {l}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// Chú thích hình khó hiểu kiểu phim tài liệu (Sếp chốt 2026-12-06, từ E003; card-rules mục 6.7): một dòng IBM Plex Mono góc dưới trái
// (cùng kiểu chữ nhãn thời điểm/nơi chốn), không hộp, không gạch đầu dòng, không icon; chỉ một dải tối mờ dần sang phải và bóng chữ để
// đọc được trên hình sáng và ở khung điện thoại (480p). Episode tính độ mờ (mờ vào/ra captionFade, hiện captionShow giây đầu cảnh).
// Thẻ thông tin từ E006 (Sếp chốt 2026-12-07, card-rules mục 7) dùng đúng component này: cùng kiểu chữ, cùng góc dưới trái.
export const DocCaption: React.FC<{text: string; opacity: number; top: boolean}> = ({text, opacity, top}) => {
  if (!text || opacity <= 0) return null;
  const pos: React.CSSProperties = top ? {left: SAFE.x - 18, top: SAFE.y} : {left: SAFE.x - 18, bottom: SAFE.y + 6};
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div
        style={{
          position: 'absolute',
          ...pos,
          opacity,
          padding: '6px 64px 6px 18px',
          background: 'linear-gradient(90deg, rgba(5,8,15,0.55) 0%, rgba(5,8,15,0.35) 70%, rgba(5,8,15,0) 100%)',
          fontFamily: FONT.mono,
          fontWeight: 500,
          fontSize: 32,
          lineHeight: 1.2,
          letterSpacing: 0.5,
          color: C.white,
          // ≤ 70 ký tự (config captions.chars_max) luôn vừa một dòng; chặn an toàn: không tràn khung 1920, tối đa 2 dòng
          maxWidth: 1920 - 2 * SAFE.x,
          boxSizing: 'border-box',
          whiteSpace: 'normal',
          overflow: 'hidden',
          display: '-webkit-box',
          WebkitBoxOrient: 'vertical',
          WebkitLineClamp: 2,
          textShadow: '0 1px 2px rgba(0,0,0,0.95), 0 0 10px rgba(0,0,0,0.7)',
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

// Thanh dòng thời gian chạy của chương (Sếp chốt 2026-12-07, từ E006): kiểu phim tài liệu, gọn, không kiểu slide. Một đường mảnh sát mép
// dưới, hai mốc Mono nhỏ ở hai đầu, chấm sáng chạy theo tiến độ chương. Nằm dưới chú thích/thẻ góc dưới trái (đáy thẻ SAFE.y + 6 = 58 px,
// đỉnh thanh ~40 px) và dưới phụ đề tiếng gốc (OTON_BOTTOM 96 px); không lên nửa phải trên (logo R). Không tính vào trần lớp chữ.
export const ChapterBar: React.FC<{left: string; right: string; progress: number; opacity: number}> = ({left, right, progress, opacity}) => {
  if (opacity <= 0) return null;
  const p = Math.max(0, Math.min(1, progress));
  const txt: React.CSSProperties = {
    fontFamily: FONT.mono,
    fontSize: 18,
    lineHeight: 1,
    letterSpacing: 0.5,
    color: C.white,
    opacity: 0.85,
    whiteSpace: 'nowrap',
    textShadow: '0 1px 2px rgba(0,0,0,0.95)',
  };
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: SAFE.x, right: SAFE.x, bottom: 18, height: 22, display: 'flex', alignItems: 'center', gap: 14, opacity}}>
        <div style={txt}>{left}</div>
        <div style={{position: 'relative', flex: 1, height: 2, background: 'rgba(255,255,255,0.28)'}}>
          <div style={{position: 'absolute', left: 0, top: 0, height: 2, width: `${p * 100}%`, background: 'rgba(255,255,255,0.75)'}} />
          <div style={{position: 'absolute', left: `calc(${p * 100}% - 4px)`, top: -3, width: 8, height: 8, borderRadius: 4, background: C.white, boxShadow: '0 0 6px rgba(0,0,0,0.8)'}} />
        </div>
        <div style={txt}>{right}</div>
      </div>
    </AbsoluteFill>
  );
};

// [v59 thử nghiệm] Thẻ Cấp 2 (thẻ thông tin người/mốc/vật + chú thích hình khó hiểu): Mono 38 px (thay 32), đáy chữ ở 104 px (thay 58),
// vạch nhấn xanh băng 3 px bên trái cho thẻ thông tin (chú thích hình giữ kiểu không vạch). Một dòng, ≤ 70 ký tự (70 × 22,8 px ≈ 1.596 px < 1.792).
// Có phụ đề tiếng gốc: lên góc trên trái (như cũ). Vùng đáy 0-40 px để trống cho thanh YouTube.
export const InfoCard2: React.FC<{text: string; opacity: number; top: boolean; accent?: boolean}> = ({text, opacity, top, accent = true}) => {
  if (!text || opacity <= 0) return null;
  const K = V59.tier2;
  const pos: React.CSSProperties = top ? {left: K.left - K.padL, top: SAFE.y + 8} : {left: K.left - K.padL, bottom: K.bottom};
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div
        style={{
          position: 'absolute',
          ...pos,
          opacity,
          padding: `${K.padY}px ${K.padR}px ${K.padY}px ${K.padL}px`,
          borderLeft: accent ? `${K.accent}px solid ${C.ice}` : undefined,
          background: 'linear-gradient(90deg, rgba(5,8,15,0.74) 0%, rgba(5,8,15,0.55) 65%, rgba(5,8,15,0) 100%)',
          fontFamily: FONT.mono,
          fontWeight: 500,
          fontSize: K.font,
          lineHeight: 1.2,
          letterSpacing: 0.3,
          color: C.white,
          whiteSpace: 'nowrap',
          maxWidth: 1920 - 2 * K.left + K.padL,
          overflow: 'hidden',
          boxSizing: 'border-box',
          textShadow: '0 1px 2px rgba(0,0,0,0.95), 0 0 10px rgba(0,0,0,0.6)',
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

// [v59 thử nghiệm] Thanh dòng thời gian chương: đáy ở 40 px (thay 18), chữ Mono 26 px (thay 18), cao 30 px → chiếm 40-70 px;
// không bị xén khi ảnh chụp/trình phát cắt ~20 px đáy; nằm dưới thẻ Cấp 2 (đáy 104 px), khe 34 px.
export const ChapterBar59: React.FC<{left: string; right: string; progress: number; opacity: number}> = ({left, right, progress, opacity}) => {
  if (opacity <= 0) return null;
  const K = V59.bar;
  const p = Math.max(0, Math.min(1, progress));
  const txt: React.CSSProperties = {
    fontFamily: FONT.mono,
    fontWeight: 500,
    fontSize: K.font,
    lineHeight: 1,
    letterSpacing: 0.4,
    color: C.white,
    opacity: 0.9,
    whiteSpace: 'nowrap',
    textShadow: '0 1px 2px rgba(0,0,0,0.95), 0 0 6px rgba(0,0,0,0.7)',
  };
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* màn tối mờ dần ở đáy (170 px): thanh và thẻ Cấp 2 đọc được cả trên nền sáng (đế sa bàn trắng, sàn xưởng) */}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 170, opacity, background: 'linear-gradient(0deg, rgba(5,8,15,0.78) 0%, rgba(5,8,15,0.5) 38%, rgba(5,8,15,0) 100%)'}} />
      <div style={{position: 'absolute', left: SAFE.x, right: SAFE.x, bottom: K.bottom, height: K.height, display: 'flex', alignItems: 'center', gap: 18, opacity}}>
        <div style={txt}>{left}</div>
        <div style={{position: 'relative', flex: 1, height: 2, background: 'rgba(255,255,255,0.3)', boxShadow: '0 0 0 1px rgba(5,8,15,0.35)'}}>
          <div style={{position: 'absolute', left: 0, top: 0, height: 2, width: `${p * 100}%`, background: C.ice}} />
          <div style={{position: 'absolute', left: `calc(${p * 100}% - ${K.dot / 2}px)`, top: -(K.dot - 2) / 2, width: K.dot, height: K.dot, borderRadius: K.dot / 2, background: C.white, boxShadow: '0 0 0 2px rgba(5,8,15,0.7)'}} />
        </div>
        <div style={txt}>{right}</div>
      </div>
    </AbsoluteFill>
  );
};
