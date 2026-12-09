// [v59 thử nghiệm, chỉ ở worktree visual-v59-proto] 4 khung mẫu cho đề xuất đồ họa & thẻ v5.9 (research/visual-v59-proto/).
// Render: npx remotion still src/index.ts ProtoV59 out.png --props='{"f":"01"}' --frame=45 --public-dir=<research/visual-v59-proto/public>
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {C, LOOK} from './theme';
import {useFonts} from './fonts';
import {applySkin} from './skins';
import {Grain, Vignette} from './components/Fx';
import {Callout, CornerBracket} from './components/Callout';
import type {BracketSpec, CalloutSpec} from './components/Callout';
import {ChapterBar59, HeroCard, InfoCard2} from './components/V59'; // từ 2026-12-09 bộ dựng v5.9 nằm ở components/V59.tsx
import {LogoBug} from './components/LogoBug';

export type ProtoProps = {f: '01' | '02' | '03' | '04'};

const GRID = 'rgba(143,211,255,0.07)';

// toạ độ khung 1920x1080 (kiểm chạm vật: research/visual-v59-proto/src/check_overlap.py đọc cùng bảng này từ layout.json)
export const LAYOUT = {
  g6a: {left: 236, top: 318, w: 470}, // NASA S65-64040, 792x1029
  g7: {left: 930, top: 556, w: 800}, // NASA S65-63194, 1466x657
};

const F01_CALLOUTS: CalloutSpec[] = [
  {ax: 512, ay: 437, ex: 652, ey: 297, lx: 712, text: 'Gemini 6A', sub: 'Schirra · Stafford'},
  {ax: 1398, ay: 688, ex: 1228, ey: 518, lx: 1168, text: 'Gemini 7', sub: 'Borman · Lovell'},
];

const F03_BRACKETS: BracketSpec[] = [
  {x: 403, y: 186, w: 405, h: 169, cross: false},
  {x: 720, y: 365, w: 224, h: 241, cross: true},
];
const F03_CALLOUTS: CalloutSpec[] = [
  {ax: 808, ay: 186, ex: 894, ey: 100, lx: 940, text: 'Gasgenerator', sub: 'treibt die Turbine an', noAnchor: true},
  {ax: 944, ay: 365, ex: 1099, ey: 210, lx: 1300, text: 'Turbine', sub: 'eine Welle, zwei Pumpen', noAnchor: true},
];

const Grid: React.FC = () => (
  <AbsoluteFill style={{backgroundImage: `linear-gradient(${GRID} 1px, transparent 1px), linear-gradient(90deg, ${GRID} 1px, transparent 1px)`, backgroundSize: '80px 80px'}} />
);

export const Proto: React.FC<ProtoProps> = ({f}) => {
  const skin = applySkin('raumzeugen');
  useFonts();
  const logo = skin.logo ? <LogoBug plan={{start: 0, end: 9999, hide: []}} cfg={skin.logo} /> : null;

  if (f === '01') {
    // sa bàn: nền lưới tối + 2 tàu (ảnh thật NASA cắt nền); nhãn ở vùng trống, đường dẫn gập 45°, không chữ nào trên thân tàu
    return (
      <AbsoluteFill style={{background: C.bg}}>
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 1100px 520px at 50% 0%, rgba(120,170,220,0.22) 0%, rgba(5,8,15,0) 70%)'}} />
        <Grid />
        <Img src={staticFile('proto/gemini6a_s65-64040.png')} style={{position: 'absolute', left: LAYOUT.g6a.left, top: LAYOUT.g6a.top, width: LAYOUT.g6a.w}} />
        <Img src={staticFile('proto/gemini7_s65-63194.png')} style={{position: 'absolute', left: LAYOUT.g7.left, top: LAYOUT.g7.top, width: LAYOUT.g7.w, transform: 'rotate(-14deg)', transformOrigin: '50% 50%'}} />
        {F01_CALLOUTS.map((c, i) => <Callout key={i} c={{...c, from: i * 6}} />)}
        <ChapterBar59 left="15. Dezember 1965" right="16. Dezember 1965" progress={0.38} opacity={1} />
        {logo}
      </AbsoluteFill>
    );
  }
  if (f === '02') {
    return (
      <AbsoluteFill style={{background: C.bg}}>
        <Img src={staticFile('proto/bg02.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%'}} />
        <ChapterBar59 left="12. Dezember 1965" right="13. Dezember 1965" progress={0.18} opacity={1} />
        <InfoCard2 text="12. Dezember 1965 · Cape Kennedy" opacity={1} top={false} />
        {logo}
      </AbsoluteFill>
    );
  }
  if (f === '03') {
    return (
      <AbsoluteFill style={{background: C.bg}}>
        <Img src={staticFile('proto/bg03.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%'}} />
        {F03_BRACKETS.map((b, i) => <CornerBracket key={`b${i}`} b={{...b, from: i * 10}} />)}
        {F03_CALLOUTS.map((c, i) => <Callout key={`c${i}`} c={{...c, from: 6 + i * 10}} />)}
        <ChapterBar59 left="12. Dezember 1965" right="13. Dezember 1965" progress={0.71} opacity={1} />
        {logo}
      </AbsoluteFill>
    );
  }
  // 04: cảnh 2 của hook (sau lần chuyển cảnh đầu), ảnh thật NASA S65-59967, thẻ Cấp 1 ở trên trái (dưới trái chạm bệ phóng)
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <AbsoluteFill style={{transform: 'scale(1.05)', transformOrigin: '30% 60%'}}>
        <Img src={staticFile('proto/bg04.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', filter: LOOK.clipFilter}} />
      </AbsoluteFill>
      <Vignette k={0.45} inner={60} />
      <HeroCard kicker="12. Dezember 1965 · 9:54 Uhr · Startkomplex 19" head="1,2 Sekunden" sub="nach der Zündung fällt am Heck ein Stecker heraus" d={150} at="tl" />
      <Grain opacity={0.06} seed={3} />
      {logo}
    </AbsoluteFill>
  );
};
