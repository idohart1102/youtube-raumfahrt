// V4: footage-first cut. Every clip in public/clips is used exactly once (see ../../edl.json).
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {
  C,
  Check,
  Counter,
  Credit,
  Ecg,
  FPS,
  Grain,
  Kicker,
  LowerThird,
  MONO,
  SANS,
  S_Flat,
  S_Orbit,
  Vignette,
  f,
  fadeIn,
  rel,
  TOTAL_FRAMES,
} from './Laika';

// clip lengths (seconds) as cut in edl.json
const LEN: Record<string, number> = {
  c01: 2.8, c02: 3.9, c03: 2.6, c04: 2.6, c05: 4.9, c06: 3.0, c07: 2.6, c08: 3.9, c09: 4.0, c10: 4.0, c11: 3.4,
  c12: 3.9, c13: 3.3, c14: 3.1, c15: 3.3, c16: 2.4, c18: 3.1, c19: 2.1, c20: 2.6, c21: 2.1, c22: 3.7, c23: 3.3,
  c24: 2.2, c25: 4.6, c27: 3.4, c28: 3.2, c29: 9.6, c30: 5.9, c31: 5.0, c32: 4.0, c33: 3.0,
};

const SRC = {
  nr: 'Universal Newsreel 1957/58 · gemeinfrei',
  sis: 'Archiv: „Soviets in Space“ (1968), US-Nationalarchiv · gemeinfrei',
  sym: 'Symbolbild · „Soviets in Space“ (1968), US-Nationalarchiv',
  nasa: 'Video: NASA',
};

// Footage clip: cover-fit, gentle push-in, slowed down only if the slot is longer than the clip
const Clip: React.FC<{id: string; d: number; tint?: number; bw?: boolean; zoom?: [number, number]; blur?: number}> = ({
  id,
  d,
  tint = 0.15,
  bw = false,
  zoom = [1.04, 1.12],
  blur = 0,
}) => {
  const frame = useCurrentFrame();
  const len = LEN[id] * FPS;
  const rate = Math.max(0.8, Math.min(1, len / d));
  const sc = interpolate(frame, [0, d], zoom);
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <OffthreadVideo
        src={staticFile(`clips/${id}.mp4`)}
        muted
        playbackRate={rate}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `scale(${sc})`,
          filter: `${bw ? 'grayscale(1) ' : 'saturate(0.85) '}contrast(1.05)${blur ? ` blur(${blur}px)` : ''}`,
        }}
      />
      <AbsoluteFill style={{background: `rgba(5,8,15,${tint})`}} />
      <Vignette />
      <AbsoluteFill style={{background: 'linear-gradient(to top, rgba(0,0,0,0.7) 0%, rgba(0,0,0,0) 42%)'}} />
    </AbsoluteFill>
  );
};

const Still: React.FC<{src: string; d: number; from?: number; to?: number; filter?: string}> = ({src, d, from = 1.08, to = 1.2, filter}) => {
  const frame = useCurrentFrame();
  const sc = interpolate(frame, [0, d], [from, to]);
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc})`, filter}} />
      <Vignette />
      <AbsoluteFill style={{background: 'linear-gradient(to top, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0) 45%)'}} />
    </AbsoluteFill>
  );
};

const Chip: React.FC<{k: string; v: string; at: number}> = ({k, v, at}) => {
  const frame = useCurrentFrame();
  const a = fadeIn(frame, at, 12);
  return (
    <div style={{position: 'absolute', left: 96, bottom: 120, opacity: a, transform: `translateY(${(1 - a) * 20}px)`}}>
      <Kicker style={{fontSize: 24}}>{k}</Kicker>
      <div style={{fontFamily: SANS, fontSize: 64, fontWeight: 600, color: C.ink, marginTop: 6, textShadow: '0 2px 20px rgba(0,0,0,0.9)'}}>{v}</div>
    </div>
  );
};

const Big: React.FC<{k?: string; v: React.ReactNode; at?: number; color?: string; top?: number; size?: number; kcolor?: string}> = ({
  k,
  v,
  at = 0,
  color = C.ink,
  top = 170,
  size = 96,
  kcolor = C.ice,
}) => {
  const frame = useCurrentFrame();
  const a = fadeIn(frame, at, 12);
  return (
    <div style={{position: 'absolute', left: 120, top, opacity: a, transform: `translateY(${(1 - a) * 16}px)`}}>
      {k && <Kicker color={kcolor} style={{fontSize: 24}}>{k}</Kicker>}
      <div style={{fontFamily: SANS, fontSize: size, fontWeight: 700, color, textShadow: '0 4px 30px rgba(0,0,0,0.85)'}}>{v}</div>
    </div>
  );
};

type Shot = {t0: number; t1: number; render: (s: number, d: number) => React.ReactNode};

const SHOTS: Shot[] = [
  {t0: 0, t1: 2.7, render: (s, d) => (<><Clip id="c01" d={d} bw /><LowerThird kicker="BAIKONUR · KASACHSTAN" title="3. November 1957" at={3} /><Credit text={SRC.nr} /></>)},
  {t0: 2.7, t1: 6.3, render: (s, d) => (<><Clip id="c02" d={d} bw /><Credit text={SRC.nr} /></>)},
  {t0: 6.3, t1: 8.2, render: (s, d) => (<><Still src="stamp-romania.jpg" d={d} from={1.1} to={1.2} /><LowerThird kicker="PASSAGIERIN" title="Laika" at={3} /><Credit text="Briefmarke Rumänien 1959 · gemeinfrei" /></>)},
  {t0: 8.2, t1: 10.5, render: (s, d) => (<><Clip id="c03" d={d} tint={0.35} /><Credit text={SRC.sis} /></>)},
  {t0: 10.5, t1: 13.3, render: (s, d) => (<><Clip id="c04" d={d} tint={0.35} /><Credit text={SRC.sis} /></>)},
  {t0: 13.3, t1: 18.1, render: (s, d) => (<><Clip id="c05" d={d} bw tint={0.55} /><TitleOverlay start={s} /></>)},
  {t0: 18.1, t1: 21.1, render: (s, d) => (<><Clip id="c06" d={d} /><Chip k="HERKUNFT" v="Straßenhündin aus Moskau" at={rel(18.3, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 21.1, t1: 24.2, render: (s, d) => (<><Clip id="c07" d={d} /><Chip k="STECKBRIEF" v="ca. 3 Jahre · ca. 6 kg" at={2} /><Credit text={SRC.sym} /></>)},
  {t0: 24.2, t1: 28.1, render: (s, d) => (<><Clip id="c08" d={d} /><Chip k="AUSWAHL" v="gezielt Streuner" at={rel(25.5, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 28.1, t1: 32.0, render: (s, d) => (<><Clip id="c09" d={d} /><Chip k="DIE IDEE" v="an Hunger und Kälte gewöhnt" at={rel(30.5, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 32.0, t1: 36.0, render: (s, d) => (<><Clip id="c10" d={d} tint={0.3} /><Big k="PROBLEM" v="über das niemand laut spricht" size={64} at={4} /><Credit text={SRC.sym} /></>)},
  {t0: 36.0, t1: 39.3, render: (s, d) => (<><Clip id="c11" d={d} tint={0.35} /><BuildTimeline /><Credit text={SRC.sym} /></>)},
  {t0: 39.3, t1: 43.2, render: (s, d) => (<><Clip id="c12" d={d} tint={0.3} /><Chip k="ZIEL" v="7. November · 40. Jahrestag der Revolution" at={2} /><Credit text={SRC.sis} /></>)},
  {t0: 43.2, t1: 46.4, render: (s, d) => (<><Clip id="c13" d={d} tint={0.5} /><NoReturn /><Credit text={SRC.sis} /></>)},
  {t0: 46.4, t1: 49.5, render: (s, d) => (<><Clip id="c14" d={d} /><LowerThird kicker="ARZT DES PROGRAMMS" title="Wladimir Jasdowski" at={rel(47.4, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 49.5, t1: 52.7, render: (s, d) => (<><Clip id="c15" d={d} /><Credit text={SRC.sym} /></>)},
  {t0: 52.7, t1: 55.1, render: (s, d) => (<><Clip id="c16" d={d} /><Credit text={SRC.sym} /></>)},
  {t0: 55.1, t1: 58.7, render: (s, d) => (<><Clip id="c18" d={d} tint={0.25} /><Quote at={rel(57.2, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 58.7, t1: 60.56, render: (s, d) => (<><Clip id="c19" d={d} tint={0.4} /><Credit text={SRC.sis} /></>)},
  {t0: 60.56, t1: 62.5, render: (s, d) => (<><Clip id="c33" d={d} bw /><Big k="START" v="3. November 1957" size={64} at={3} /><Credit text={SRC.nr} /></>)},
  {t0: 62.5, t1: 65.3, render: (s, d) => (<><Clip id="c20" d={d} tint={0.45} /><Heart /><Credit text={SRC.sym} /></>)},
  {t0: 65.3, t1: 67.3, render: (s, d) => (<><Clip id="c21" d={d} bw /><Big k="SPUTNIK 2" v="Umlaufbahn erreicht" size={64} at={3} /><Credit text={SRC.nr} /></>)},
  {t0: 67.3, t1: 73.0, render: (s) => <S_Orbit start={s} />},
  {t0: 73.0, t1: 76.7, render: (s, d) => (<><Clip id="c22" d={d} tint={0.3} /><Thermo start={s} /><Credit text={SRC.nasa} /></>)},
  {t0: 76.7, t1: 80.2, render: (s) => <S_Flat start={s} />},
  {t0: 80.2, t1: 82.8, render: (s, d) => (<><Clip id="c23" d={d} bw /><LowerThird kicker="MOSKAU" title="die offizielle Version" at={3} /><Credit text={SRC.nr} /></>)},
  {t0: 82.8, t1: 88.3, render: (s, d) => (<><Clip id="c24" d={d} bw blur={6} tint={0.5} /><Paper start={s} /></>)},
  {t0: 88.3, t1: 92.0, render: (s, d) => (<><Clip id="c32" d={d} tint={0.35} /><Big k="NACH" v="45 Jahren" color={C.ice} size={110} /><LowerThird kicker="WELTRAUMKONGRESS HOUSTON · 2002" title="Dimitri Malaschenkow" at={rel(89.9, s)} /><Credit text={SRC.sym} /></>)},
  {t0: 92.0, t1: 97.5, render: (s, d) => (<><Clip id="c25" d={d} tint={0.45} /><Big k="TODESURSACHE" kcolor={C.red} v="Hitze und Stress" at={rel(92.98, s)} /><Big v={<span style={{fontSize: 48, fontWeight: 500, color: C.ink}}>wahrscheinlich 5 bis 7 Stunden nach dem Start</span>} top={330} at={rel(95.08, s)} /><Credit text={SRC.nasa} /></>)},
  {t0: 97.5, t1: 101.0, render: (s, d) => (<><Still src="sputnik2-sky-1958.jpg" d={d} filter="grayscale(1) contrast(1.15)" /><LowerThird kicker="SPUTNIK 2 ÜBER FLORIDA" title="März 1958" at={3} /><Big k="IM ORBIT" v={<><Counter from={100} to={162} at={rel(98.86, s)} dur={20} /> Tage</>} at={rel(98.6, s)} /><Credit text="Foto: U.S. Air Force · gemeinfrei" /></>)},
  {t0: 101.0, t1: 104.3, render: (s, d) => (<><Clip id="c27" d={d} tint={0.3} /><Big k="ERDUMRUNDUNGEN" v={<Counter from={0} to={2570} at={rel(102.26, s)} dur={18} />} color={C.ice} /><Credit text={SRC.nasa} /></>)},
  {t0: 104.3, t1: 107.4, render: (s, d) => (<><Clip id="c28" d={d} tint={0.45} /><Streak d={d} /><LowerThird kicker="14. APRIL 1958" title="verglüht" at={4} /><Credit text={SRC.nasa} /></>)},
  {t0: 107.4, t1: 116.95, render: (s, d) => (<><Clip id="c29" d={d} tint={0.6} zoom={[1.02, 1.1]} /><GasenkoQuote start={s} /><Credit text={SRC.sis} /></>)},
  {t0: 116.95, t1: 122.7, render: (s, d) => (<><Clip id="c30" d={d} tint={0.35} /><Big k="3. NOVEMBER 2027" v={<><Counter from={60} to={70} at={10} dur={40} /> Jahre</>} size={150} top={340} /><Credit text={SRC.nasa} /></>)},
  {t0: 122.7, t1: 127.6, render: (s, d) => (<><Clip id="c31" d={d} tint={0.35} /><Credit text={SRC.sis} /></>)},
  {t0: 127.6, t1: 999, render: (s, d) => (<EndStill start={s} d={d} />)},
];

const TitleOverlay: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const at = rel(15.0, start);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 220, letterSpacing: 40, color: C.ink, opacity: fadeIn(frame, 2, 16)}}>LAIKA</div>
      <div style={{opacity: fadeIn(frame, at), display: 'flex', gap: 22, alignItems: 'baseline'}}>
        <span style={{fontFamily: SANS, fontSize: 44, color: C.ink}}>Die ganze Wahrheit kam erst</span>
        <span style={{fontFamily: SANS, fontSize: 64, fontWeight: 700, color: C.ice}}><Counter from={0} to={45} at={at} dur={30} /> Jahre</span>
        <span style={{fontFamily: SANS, fontSize: 44, color: C.ink}}>später.</span>
      </div>
    </AbsoluteFill>
  );
};

const BuildTimeline: React.FC = () => {
  const frame = useCurrentFrame();
  const bar = interpolate(frame, [4, 50], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 120, right: 120, bottom: 110, opacity: fadeIn(frame, 0)}}>
      <Kicker style={{fontSize: 24}}>BAUZEIT SPUTNIK 2</Kicker>
      <div style={{fontFamily: SANS, fontSize: 96, fontWeight: 700, color: C.ink, textShadow: '0 4px 30px rgba(0,0,0,0.85)'}}>
        nur <Counter from={1} to={4} at={4} dur={40} /> Wochen
      </div>
      <div style={{position: 'relative', height: 70, marginTop: 10}}>
        <div style={{position: 'absolute', top: 30, left: 0, width: '100%', height: 2, background: 'rgba(143,211,255,0.4)'}} />
        <div style={{position: 'absolute', top: 28, left: 0, width: `${bar * 100}%`, height: 6, background: C.ice}} />
        {Array.from({length: 31}, (_, i) => (
          <div key={i} style={{position: 'absolute', left: `${(i / 30) * 100}%`, top: 22, width: 2, height: i % 7 === 0 ? 20 : 10, background: 'rgba(143,211,255,0.6)'}} />
        ))}
        <div style={{position: 'absolute', left: 0, top: 48, fontFamily: MONO, fontSize: 22, color: C.ink}}>4. OKT · SPUTNIK 1</div>
        <div style={{position: 'absolute', right: 0, top: 48, fontFamily: MONO, fontSize: 22, color: C.ice}}>3. NOV · SPUTNIK 2</div>
      </div>
    </div>
  );
};

const NoReturn: React.FC = () => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [6, 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 120, bottom: 120, display: 'flex', alignItems: 'center', gap: 36, opacity: fadeIn(frame, 0)}}>
      <svg width={100} height={100}>
        <line x1={10} y1={10} x2={10 + 80 * x} y2={10 + 80 * x} stroke={C.red} strokeWidth={11} strokeLinecap="round" />
        <line x1={90} y1={10} x2={90 - 80 * x} y2={10 + 80 * x} stroke={C.red} strokeWidth={11} strokeLinecap="round" />
      </svg>
      <div>
        <Kicker color={C.red} style={{fontSize: 24}}>RÜCKKEHR ZUR ERDE</Kicker>
        <div style={{fontFamily: SANS, fontSize: 80, fontWeight: 700, color: C.red, textShadow: '0 4px 30px rgba(0,0,0,0.85)'}}>nicht vorgesehen</div>
      </div>
    </div>
  );
};

const Quote: React.FC<{at: number}> = ({at}) => {
  const frame = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 96, bottom: 130, opacity: fadeIn(frame, at, 16), fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: 66, color: C.ink, textShadow: '0 2px 24px rgba(0,0,0,0.95)'}}>
      „ihr noch etwas Gutes tun“
    </div>
  );
};

const Heart: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      <Big k="HERZFREQUENZ" v={<><Counter from={103} to={240} at={6} dur={55} /> <span style={{fontSize: 44, color: C.ink}}>Schläge/min</span></>} />
      <Ecg rate={(fr) => interpolate(fr, [0, 70], [1.8, 4.0], {extrapolateRight: 'clamp'})} y={820} color={C.red} />
      <div style={{opacity: fadeIn(frame, 0)}} />
    </>
  );
};

const Thermo: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const T = interpolate(frame, [rel(74.42, start), rel(74.42, start) + 50], [15, 41], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const col = T > 30 ? C.red : C.ice;
  return (
    <div style={{position: 'absolute', right: 160, top: 200, textAlign: 'center', opacity: fadeIn(frame, 0)}}>
      <Kicker style={{fontSize: 24}}>KABINE</Kicker>
      <div style={{width: 64, height: 460, margin: '24px auto', border: `3px solid ${col}`, borderRadius: 32, position: 'relative', overflow: 'hidden', background: 'rgba(0,0,0,0.35)'}}>
        {[10, 20, 30, 40].map((v) => (
          <div key={v} style={{position: 'absolute', left: 0, width: 18, bottom: `${(v / 45) * 100}%`, height: 2, background: 'rgba(233,238,245,0.7)'}} />
        ))}
        <div style={{position: 'absolute', bottom: 0, width: '100%', height: `${(T / 45) * 100}%`, background: col, opacity: 0.85}} />
      </div>
      <div style={{fontFamily: SANS, fontSize: 88, fontWeight: 700, color: col, textShadow: '0 4px 30px rgba(0,0,0,0.85)'}}>{T >= 40.5 ? 'über 40' : Math.round(T)} °C</div>
    </div>
  );
};

const Paper: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const stamp = rel(85.58, start);
  const s = interpolate(frame, [stamp, stamp + 6], [2.2, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 380, top: 280, width: 1160, padding: '70px 80px', background: '#e9e4d8', color: '#1c1c1c', boxShadow: '0 40px 100px rgba(0,0,0,0.7)', transform: 'rotate(-1.2deg)', opacity: fadeIn(frame, 0)}}>
      <div style={{fontFamily: MONO, fontSize: 22, letterSpacing: 5, color: '#555'}}>OFFIZIELLE VERSION · 1957</div>
      <div style={{fontFamily: 'Georgia, serif', fontSize: 64, lineHeight: 1.25, marginTop: 30}}>
        „Laika lebte eine Woche
        <br />
        und schlief schmerzlos ein.“
      </div>
      {frame >= stamp && (
        <div style={{position: 'absolute', right: -40, top: -50, transform: `rotate(-12deg) scale(${s})`, border: `8px solid ${C.red}`, color: C.red, fontFamily: SANS, fontWeight: 800, fontSize: 90, padding: '6px 30px', letterSpacing: 8}}>FALSCH</div>
      )}
    </div>
  );
};

const Streak: React.FC<{d: number}> = ({d}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [6, d - 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <svg width={1920} height={1080} style={{position: 'absolute'}}>
      <defs>
        <linearGradient id="st" x1="0" x2="1">
          <stop offset="0" stopColor="#ffb36b" stopOpacity={0} />
          <stop offset="1" stopColor="#fff4e0" stopOpacity={1} />
        </linearGradient>
      </defs>
      <line x1={200 + 1300 * p - 380} y1={200 + 260 * p - 76} x2={200 + 1300 * p} y2={200 + 260 * p} stroke="url(#st)" strokeWidth={6} />
    </svg>
  );
};

const GasenkoQuote: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 240, top: 250, width: 1440}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, opacity: fadeIn(frame, 6)}}>
        <div style={{width: 4, height: 26, background: C.ice}} />
        <div style={{fontFamily: MONO, fontSize: 26, letterSpacing: 5, color: C.ice}}>OLEG GASENKO · 1998</div>
      </div>
      <div style={{fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: 66, lineHeight: 1.3, color: C.ink, marginTop: 40, opacity: fadeIn(frame, rel(111.6, start), 18), textShadow: '0 2px 24px rgba(0,0,0,0.9)'}}>
        „Wir haben aus dieser Mission nicht genug gelernt, um den Tod des Hundes zu rechtfertigen.“
      </div>
    </div>
  );
};

const EndStill: React.FC<{start: number; d: number}> = ({start, d}) => {
  const frame = useCurrentFrame();
  const out = interpolate(frame, [d - 40, d], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: out}}>
      <Still src="stamp-albania.jpg" d={d} from={1.05} to={1.15} filter="saturate(0.7) brightness(0.75)" />
      <div style={{position: 'absolute', left: 96, bottom: 130, opacity: fadeIn(frame, Math.max(0, rel(125.98, start)), 20), fontFamily: SANS, fontSize: 64, fontWeight: 600, color: C.ink, textShadow: '0 2px 24px rgba(0,0,0,0.9)'}}>
        Sie wusste nie, wo sie war.
      </div>
      <Credit text="Briefmarke Albanien 1962 · gemeinfrei" />
    </AbsoluteFill>
  );
};

export const LaikaV4: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    {SHOTS.map((sh, i) => {
      const from = f(sh.t0);
      const to = sh.t1 >= 999 ? TOTAL_FRAMES : f(sh.t1);
      return (
        <Sequence key={i} from={from} durationInFrames={to - from}>
          {sh.render(sh.t0, to - from)}
        </Sequence>
      );
    })}
    <Grain />
    <Audio src={staticFile('voice.wav')} />
    <Audio
      src={staticFile('music.wav')}
      volume={(fr) => interpolate(fr, [f(58), f(61), f(76), f(80), f(107), f(110)], [0.3, 0.5, 0.5, 0.3, 0.3, 0.22], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}
    />
    <Sequence from={f(60.56) - 10}><Audio src={staticFile('whoosh.wav')} volume={0.3} /></Sequence>
    <Sequence from={f(62.7)}><Audio src={staticFile('heartbeat.wav')} volume={0.9} /></Sequence>
    <Sequence from={f(77.0)}><Audio src={staticFile('flatline.wav')} volume={0.45} /></Sequence>
    <Sequence from={f(85.58) + 4}><Audio src={staticFile('stamp.wav')} volume={0.9} /></Sequence>
  </AbsoluteFill>
);
