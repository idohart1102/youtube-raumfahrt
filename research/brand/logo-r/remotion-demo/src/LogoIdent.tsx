// Ident ngắn (1,6 s): chữ R hiện, quỹ đạo vẽ một vòng, vệ tinh đỏ bật lên. Không âm thanh riêng (để nhạc tập tự lo).
// Dùng 3 lớp rời: raumzeugen-r-layer-{letter,orbit,dot}-2048.png (cùng khung).
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export type LogoIdentProps = {size?: number; bg?: string; hold?: number};

export const LogoIdent: React.FC<LogoIdentProps> = ({size = 360, bg = '#05080f'}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = f / fps;
  const total = durationInFrames / fps;
  const ease = Easing.bezier(0.22, 1, 0.36, 1);
  const letter = interpolate(t, [0, 0.35], [0, 1], {extrapolateRight: 'clamp', easing: ease});
  const sweep = interpolate(t, [0.2, 0.95], [0, 360], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const dot = interpolate(t, [0.85, 1.05], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const out = interpolate(t, [total - 0.3, total], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const box: React.CSSProperties = {position: 'absolute', width: size, height: size, left: '50%', top: '50%',
    transform: 'translate(-50%,-50%)'};
  // quỹ đạo lộ dần theo góc quét (mặt nạ conic, tâm ở giữa bụng chữ R)
  const mask = `conic-gradient(from 20deg at 62% 30%, #000 ${sweep}deg, transparent ${sweep + 0.5}deg)`;
  return (
    <AbsoluteFill style={{backgroundColor: bg, opacity: out}}>
      <Img src={staticFile('raumzeugen-r-layer-letter-2048.png')}
        style={{...box, opacity: letter, transform: `translate(-50%,-50%) scale(${0.96 + 0.04 * letter})`}} />
      <Img src={staticFile('raumzeugen-r-layer-orbit-2048.png')}
        style={{...box, WebkitMaskImage: mask, maskImage: mask}} />
      <Img src={staticFile('raumzeugen-r-layer-dot-2048.png')}
        style={{...box, opacity: dot, transform: `translate(-50%,-50%) scale(${0.98 + 0.02 * dot})`}} />
    </AbsoluteFill>
  );
};
