// Phụ đề tiếng gốc: chữ trắng trên hộp đen mờ, giữa phía dưới; tên người nói chữ mono xanh băng.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C, FONT} from '../theme';
import {useFade} from './Fx';

export const OTON_BOTTOM = 96;

export const OTonSub: React.FC<{sub: string; who?: string; d: number}> = ({sub, who, d}) => {
  const o = useFade(d, 6, 6);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: OTON_BOTTOM, display: 'flex', justifyContent: 'center', opacity: o}}>
        <div style={{background: 'rgba(0,0,0,0.62)', padding: '14px 30px 12px', maxWidth: 1400, textAlign: 'center'}}>
          <div style={{fontFamily: FONT.sans, fontWeight: 500, fontSize: 46, lineHeight: 1.25, color: C.white}}>{sub}</div>
          {who ? <div style={{fontFamily: FONT.mono, fontWeight: 400, fontSize: 24, color: C.ice, marginTop: 6}}>{who}</div> : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};
