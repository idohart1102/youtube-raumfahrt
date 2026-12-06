// Nhãn nhỏ IBM Plex Mono: chú thích (nhãn thời điểm) góc dưới trái; "Symbolbild" chỉ còn ở E001 (Episode.legacySymbolbild). "KI-Illustration" góc trên phải chỉ còn cho E001
// (Episode.legacyAiLabel); từ E002 không có nhãn báo AI trên hình (hiến pháp 4.8 Điều 3 mục 9).
// Khi có phụ đề tiếng gốc, nhãn dưới trái dời lên góc trên trái để không đụng hộp phụ đề.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C, FONT, SAFE} from '../theme';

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
