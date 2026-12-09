// Thẻ trên hình theo docs/card-rules.md: dòng chính ≥ 58 px, nhãn ≥ 24 px, dải tối phía sau, góc dưới trái.
// kind 'number' đặt giữa khung. Màu viền: xanh băng = thông tin, đỏ = nguy hiểm/sai (tone 'danger').
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import type {Card} from '../types';
import {C, FONT, V59, clamp} from '../theme';
import {useFade} from './Fx';

export const CardView: React.FC<{card: Card; d: number}> = ({card, d}) => {
  const frame = useCurrentFrame();
  const o = useFade(d, 8, 10);
  const slide = interpolate(frame, [0, 12], [-24, 0], clamp);
  const accent = card.tone === 'danger' ? C.red : C.ice;
  const pos = card.pos ?? (card.kind === 'number' ? 'center' : 'bl');

  if (pos === 'center') {
    const big = card.kind === 'number';
    return (
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: o, pointerEvents: 'none'}}>
        <div style={{background: C.box, padding: '30px 56px', textAlign: 'center', borderBottom: `4px solid ${accent}`, maxWidth: 1400}}>
          <div style={{fontFamily: big ? FONT.mono : FONT.sans, fontWeight: 500, fontSize: big ? 120 : 64, lineHeight: 1.1, color: big ? accent : C.white}}>
            {card.text}
          </div>
          {card.sub ? (
            <div style={{fontFamily: FONT.sans, fontWeight: 400, fontSize: 34, color: C.white, marginTop: 12, opacity: 0.9}}>{card.sub}</div>
          ) : null}
        </div>
      </AbsoluteFill>
    );
  }

  const isQuote = card.kind === 'quote';
  const isPlace = card.kind === 'place';
  const box: React.CSSProperties =
    pos === 'left'
      ? {position: 'absolute', left: 96, top: '50%', transform: `translate(${slide}px, -50%)`}
      : {position: 'absolute', left: 96, bottom: 176, transform: `translateX(${slide}px)`};
  return (
    <AbsoluteFill style={{opacity: o, pointerEvents: 'none'}}>
      <div style={{...box, maxWidth: 1100, background: C.box, borderLeft: `4px solid ${accent}`, padding: '18px 30px 20px'}}>
        <div
          style={{
            fontFamily: isQuote ? FONT.serif : isPlace ? FONT.mono : FONT.sans,
            fontStyle: isQuote ? 'italic' : 'normal',
            fontWeight: 500,
            fontSize: isPlace ? 48 : 58,
            lineHeight: 1.15,
            letterSpacing: isPlace ? 2 : 0,
            color: C.white,
          }}
        >
          {isQuote ? `„${card.text}“` : card.text}
        </div>
        {card.sub ? (
          <div
            style={{
              fontFamily: isPlace ? FONT.mono : FONT.sans,
              fontWeight: 400,
              fontSize: 30,
              color: isPlace ? accent : C.white,
              opacity: isPlace ? 1 : 0.88,
              marginTop: 8,
            }}
          >
            {card.sub}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// [v59 thử nghiệm] Thẻ Cấp 1 (thẻ hook trong 8 s đầu + mốc năm/con số trọng đại): kiểu phim tài liệu lớn, không hộp:
// dòng trên Mono 30 px xanh băng in hoa (ngày · giờ · nơi), dòng chính Barlow Condensed 104 px trắng, dòng phụ Plex Sans 36 px.
// Một vạch đứng xanh băng 4 px bên trái cả khối; nền là màn tối mờ dần (không hộp chữ nhật). Vị trí: dưới trái (mặc định) hoặc
// trên trái khi dưới trái chạm vật (vùng cấm); không bao giờ góc phải trên (logo R). Vào: vạch mọc 0,3 s, chữ trượt 12 px + mờ vào 0,4 s.
export const HeroCard: React.FC<{kicker: string; head: string; sub?: string; d: number; at?: 'bl' | 'tl'; tone?: 'info' | 'danger'}> = ({
  kicker,
  head,
  sub,
  d,
  at = 'bl',
  tone = 'info',
}) => {
  const frame = useCurrentFrame();
  const K = V59.tier1;
  const o = useFade(d, 12, 12);
  const kBar = interpolate(frame, [0, 9], [0, 1], clamp);
  const kTxt = interpolate(frame, [5, 17], [0, 1], clamp);
  const accent = tone === 'danger' ? C.red : C.ice;
  const pos: React.CSSProperties = at === 'tl' ? {left: K.left, top: K.top} : {left: K.left, bottom: K.bottom};
  const scrim =
    at === 'tl'
      ? 'radial-gradient(ellipse 1500px 560px at 0% 0%, rgba(5,8,15,0.62) 0%, rgba(5,8,15,0.35) 45%, rgba(5,8,15,0) 75%)'
      : 'radial-gradient(ellipse 1500px 560px at 0% 100%, rgba(5,8,15,0.62) 0%, rgba(5,8,15,0.35) 45%, rgba(5,8,15,0) 75%)';
  return (
    <AbsoluteFill style={{opacity: o, pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: scrim}} />
      <div style={{position: 'absolute', ...pos, maxWidth: K.maxW, display: 'flex', gap: 26}}>
        <div style={{width: 4, background: accent, transformOrigin: 'top', transform: `scaleY(${kBar})`, boxShadow: '0 0 0 1px rgba(5,8,15,0.4)'}} />
        <div style={{opacity: kTxt, transform: `translateY(${12 * (1 - kTxt)}px)`, textShadow: '0 2px 4px rgba(0,0,0,0.85), 0 0 18px rgba(0,0,0,0.5)'}}>
          <div style={{fontFamily: FONT.mono, fontWeight: 500, fontSize: K.kicker, letterSpacing: 3, color: accent, textTransform: 'uppercase', lineHeight: 1.2}}>
            {kicker}
          </div>
          <div style={{fontFamily: FONT.title, fontWeight: 600, fontSize: K.head, lineHeight: 1.0, color: C.white, marginTop: 10, letterSpacing: 0.5, textTransform: 'uppercase'}}>
            {head}
          </div>
          {sub ? (
            <div style={{fontFamily: FONT.sans, fontWeight: 400, fontSize: K.sub, lineHeight: 1.25, color: C.white, opacity: 0.92, marginTop: 12}}>{sub}</div>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};
