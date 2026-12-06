// Bản minh hoạ 10 s trên tư liệu E001: ident 1,6 s -> cảnh (bug mờ vào sau 1 s) -> ẩn bug một đoạn (giả lập thẻ full chữ).
import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, staticFile} from 'remotion';
import {LogoBug} from './LogoBug';
import {LogoIdent} from './LogoIdent';

export const Demo: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: '#05080f'}}>
    <Sequence from={48}>
      <OffthreadVideo src={staticFile('bg.mp4')} muted />
      <LogoBug startAt={1.0} hide={[{start: 5.0, end: 6.5}]} />
    </Sequence>
    <Sequence durationInFrames={48}><LogoIdent /></Sequence>
  </AbsoluteFill>
);
