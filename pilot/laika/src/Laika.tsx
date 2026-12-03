import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

// ---------- timing ----------
export const FPS = 30;
// voice-final.wav = original TTS with a re-recorded intro (+0.14s) and inserted pauses
export const m = (t: number) =>
  t + (t >= 2.56 ? 0.14 : 0) + (t >= 60.56 ? 1.0 : 0) + (t >= 97.4 ? 1.2 : 0) + (t >= 125.9 ? 0.8 : 0);
export const f = (t: number) => Math.round(m(t) * FPS);
const VOICE_END = 131.4;
export const TOTAL_FRAMES = Math.round((VOICE_END + 1.6) * FPS);

// ---------- theme ----------
export const C = {
  bg: '#05080f',
  bg2: '#0b1220',
  ink: '#e9eef5',
  dim: '#7d8a9c',
  ice: '#8fd3ff',
  red: '#ff5a4f',
};
export const SANS = '"Avenir Next", "Helvetica Neue", Arial, sans-serif';
export const MONO = 'Menlo, "SF Mono", monospace';

export const ease = Easing.bezier(0.22, 1, 0.36, 1);
export const fadeIn = (frame: number, start: number, dur = 12) =>
  interpolate(frame, [start, start + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
export const rel = (t: number, seqStart: number) => f(t) - f(seqStart); // frame of absolute time t inside a sequence

// ---------- primitives ----------
const Stars: React.FC<{seed?: number; count?: number}> = ({seed = 7, count = 140}) => {
  const frame = useCurrentFrame();
  let s = seed;
  const rnd = () => {
    s = (s * 9301 + 49297) % 233280;
    return s / 233280;
  };
  const stars = Array.from({length: count}, () => ({x: rnd() * 1920, y: rnd() * 1080, r: rnd() * 1.4 + 0.3, p: rnd() * 6}));
  return (
    <svg width={1920} height={1080} style={{position: 'absolute'}}>
      {stars.map((st, i) => (
        <circle key={i} cx={st.x} cy={st.y} r={st.r} fill="#cfe6ff" opacity={0.25 + 0.25 * Math.sin(frame / 25 + st.p)} />
      ))}
    </svg>
  );
};

export const Card: React.FC<{children?: React.ReactNode; seed?: number}> = ({children, seed}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, ${C.bg2} 0%, ${C.bg} 70%)`}}>
    <Stars seed={seed} />
    {children}
  </AbsoluteFill>
);

export const Grain: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{pointerEvents: 'none', opacity: 0.07, mixBlendMode: 'overlay'}}>
      <svg width={1920} height={1080}>
        <filter id="g">
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={frame % 50} />
        </filter>
        <rect width="100%" height="100%" filter="url(#g)" />
      </svg>
    </AbsoluteFill>
  );
};

export const Vignette: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.7) 100%)'}} />
);

export const KenBurns: React.FC<{
  src: string;
  dur: number;
  from?: number;
  to?: number;
  x?: [number, number];
  y?: [number, number];
  filter?: string;
  position?: string;
}> = ({src, dur, from = 1.05, to = 1.18, x = [0, 0], y = [0, 0], filter, position = 'center'}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, dur], [0, 1], {extrapolateRight: 'clamp'});
  const sc = from + (to - from) * p;
  const tx = x[0] + (x[1] - x[0]) * p;
  const ty = y[0] + (y[1] - y[0]) * p;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <Img
        src={staticFile(src)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          objectPosition: position,
          transform: `scale(${sc}) translate(${tx}px, ${ty}px)`,
          filter,
        }}
      />
      <Vignette />
      <Scrim />
    </AbsoluteFill>
  );
};

export const Scrim: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(to top, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0) 45%)'}} />
);

export const Credit: React.FC<{text: string}> = ({text}) => (
  <div
    style={{
      position: 'absolute',
      right: 48,
      bottom: 36,
      fontFamily: MONO,
      fontSize: 22,
      color: 'rgba(233,238,245,0.7)',
      letterSpacing: 1,
    }}
  >
    {text}
  </div>
);

export const LowerThird: React.FC<{kicker: string; title: string; at?: number; out?: number}> = ({kicker, title, at = 0, out}) => {
  const frame = useCurrentFrame();
  const a = fadeIn(frame, at, 14);
  const o = out !== undefined ? 1 - fadeIn(frame, out, 10) : 1;
  return (
    <div style={{position: 'absolute', left: 96, bottom: 120, opacity: a * o, transform: `translateX(${(1 - a) * -30}px)`}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 14}}>
        <div style={{width: 4, height: 22, background: C.ice}} />
        <div style={{fontFamily: MONO, fontSize: 26, letterSpacing: 5, color: C.ice}}>{kicker}</div>
      </div>
      <div
        style={{
          fontFamily: SANS,
          fontWeight: 600,
          fontSize: 58,
          color: C.ink,
          marginTop: 10,
          textShadow: '0 2px 18px rgba(0,0,0,0.8)',
        }}
      >
        {title}
      </div>
    </div>
  );
};

export const Kicker: React.FC<{children: React.ReactNode; color?: string; style?: React.CSSProperties}> = ({
  children,
  color = C.ice,
  style,
}) => <div style={{fontFamily: MONO, fontSize: 28, letterSpacing: 6, color, ...style}}>{children}</div>;

export const Counter: React.FC<{from: number; to: number; at: number; dur?: number; fmt?: (n: number) => string}> = ({
  from,
  to,
  at,
  dur = 30,
  fmt = (n) => Math.round(n).toLocaleString('de-DE'),
}) => {
  const frame = useCurrentFrame();
  const v = interpolate(frame, [at, at + dur], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  return <>{fmt(v)}</>;
};

// ECG trace: beats per second grows with `rate(frame)`; flat after `flatAt`
export const Ecg: React.FC<{rate: (fr: number) => number; flatAt?: number; color?: string; y?: number}> = ({
  rate,
  flatAt,
  color = C.ice,
  y = 760,
}) => {
  const frame = useCurrentFrame();
  const W = 1920;
  const pts: string[] = [];
  // phase integrated over time so acceleration looks continuous
  let phase = 0;
  const phaseAt: number[] = [];
  for (let fr = 0; fr <= frame; fr++) {
    phase += rate(fr) / FPS;
    phaseAt.push(phase);
  }
  const span = 60; // frames visible across the screen
  for (let i = 0; i <= 240; i++) {
    const fr = frame - span + (i / 240) * span;
    const x = (i / 240) * W;
    let dy = 0;
    if (fr >= 0 && (flatAt === undefined || fr < flatAt)) {
      const ph = phaseAt[Math.max(0, Math.floor(fr))] % 1;
      if (ph > 0.1 && ph < 0.125) dy = -170 * (1 - Math.abs((ph - 0.1125) / 0.0125));
      else if (ph > 0.125 && ph < 0.145) dy = 45 * (1 - Math.abs((ph - 0.135) / 0.01));
      else if (ph > 0.3 && ph < 0.42) dy = -22 * Math.sin(((ph - 0.3) / 0.12) * Math.PI);
    }
    pts.push(`${x.toFixed(1)},${(y + dy).toFixed(1)}`);
  }
  return (
    <svg width={1920} height={1080} style={{position: 'absolute'}}>
      <polyline points={pts.join(' ')} fill="none" stroke={color} strokeWidth={4} opacity={0.9} />
      <circle cx={W} cy={y} r={0} />
    </svg>
  );
};

// ---------- scenes ----------
const S_Baikonur: React.FC<{d: number}> = ({d}) => (
  <>
    <KenBurns src="nasa-PIA16292.jpg" dur={d} from={1.0} to={1.25} filter="saturate(0.6) contrast(1.1)" />
    <LowerThird kicker="BAIKONUR · KASACHSTAN" title="3. November 1957" at={4} />
    <Credit text="Bild: NASA" />
  </>
);

const S_Rocket: React.FC<{d: number}> = ({d}) => (
  <>
    <KenBurns src="replica.jpg" dur={d} from={1.15} to={1.35} y={[60, -40]} position="50% 20%" filter="saturate(0.8)" />
    <LowerThird kicker="AN BORD" title="Sputnik 2" at={10} />
    <Credit text="Nachbau Sputnik 2 · Foto: Stolbovsky, CC BY 4.0" />
  </>
);

const S_Stamp: React.FC<{d: number}> = ({d}) => (
  <>
    <KenBurns src="stamp-romania.jpg" dur={d} from={1.12} to={1.22} x={[-60, -80]} y={[10, 0]} />
    <LowerThird kicker="PASSAGIERIN" title="Laika" at={4} />
    <Credit text="Briefmarke Rumänien 1959 · gemeinfrei" />
  </>
);

export const Check: React.FC<{label: string; at: number}> = ({label, at}) => {
  const frame = useCurrentFrame();
  const a = fadeIn(frame, at, 10);
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 28, opacity: a, transform: `translateY(${(1 - a) * 16}px)`}}>
      <div
        style={{
          width: 54,
          height: 54,
          borderRadius: 27,
          border: `3px solid ${C.ice}`,
          color: C.ice,
          fontSize: 34,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontFamily: SANS,
        }}
      >
        ✓
      </div>
      <div style={{fontFamily: SANS, fontSize: 64, fontWeight: 600, color: C.ink}}>{label}</div>
    </div>
  );
};

const S_Report: React.FC<{start: number}> = ({start}) => (
  <Card seed={3}>
    <div style={{position: 'absolute', left: 220, top: 200}}>
      <Kicker>OFFIZIELLE MELDUNG · MOSKAU</Kicker>
      <div style={{display: 'flex', flexDirection: 'column', gap: 34, marginTop: 50}}>
        <Check label="Sie lebt." at={rel(9.54, start)} />
        <Check label="Sie atmet." at={rel(10.56, start)} />
        <Check label="Ihr Herz schlägt." at={rel(11.8, start)} />
      </div>
    </div>
    <Ecg rate={() => 1.6} y={880} />
  </Card>
);

const S_Title: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sp = spring({frame, fps, config: {damping: 200}});
  const at = rel(15.0, start);
  return (
    <Card seed={11}>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
        <div
          style={{
            fontFamily: SANS,
            fontWeight: 700,
            fontSize: 220,
            letterSpacing: 40 * sp,
            color: C.ink,
            opacity: sp,
          }}
        >
          LAIKA
        </div>
        <div style={{opacity: fadeIn(frame, at), marginTop: 20, display: 'flex', gap: 22, alignItems: 'baseline'}}>
          <span style={{fontFamily: SANS, fontSize: 44, color: C.dim}}>Die ganze Wahrheit kam erst</span>
          <span style={{fontFamily: SANS, fontSize: 64, fontWeight: 700, color: C.ice}}>
            <Counter from={0} to={45} at={at} dur={36} /> Jahre
          </span>
          <span style={{fontFamily: SANS, fontSize: 44, color: C.dim}}>später.</span>
        </div>
      </AbsoluteFill>
    </Card>
  );
};

const Fact: React.FC<{k: string; v: string; at: number}> = ({k, v, at}) => {
  const frame = useCurrentFrame();
  const a = fadeIn(frame, at, 12);
  return (
    <div style={{opacity: a, transform: `translateX(${(1 - a) * 30}px)`, borderTop: '1px solid rgba(143,211,255,0.25)', paddingTop: 18}}>
      <Kicker style={{fontSize: 24}}>{k}</Kicker>
      <div style={{fontFamily: SANS, fontSize: 52, fontWeight: 600, color: C.ink, marginTop: 6}}>{v}</div>
    </div>
  );
};

const S_Profile: React.FC<{start: number; d: number}> = ({start, d}) => {
  const frame = useCurrentFrame();
  const sc = interpolate(frame, [0, d], [1, 1.06]);
  return (
    <Card seed={5}>
      <div
        style={{
          position: 'absolute',
          left: 150,
          top: 170,
          width: 700,
          height: 740,
          overflow: 'hidden',
          border: `2px solid rgba(143,211,255,0.35)`,
          boxShadow: '0 30px 80px rgba(0,0,0,0.6)',
        }}
      >
        <Img src={staticFile('stamp-albania.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc})`}} />
      </div>
      <div style={{position: 'absolute', left: 150, top: 930, fontFamily: MONO, fontSize: 18, color: C.dim}}>
        Briefmarke Albanien 1962 · gemeinfrei
      </div>
      <div style={{position: 'absolute', left: 980, top: 170, width: 800, display: 'flex', flexDirection: 'column', gap: 30}}>
        <Fact k="HERKUNFT" v="Straßen von Moskau" at={rel(18.3, start)} />
        <Fact k="ALTER" v="ca. 3 Jahre" at={rel(21.2, start)} />
        <Fact k="GEWICHT" v="ca. 6 kg" at={rel(22.6, start)} />
        <Fact k="AUSWAHL" v="gezielt Streuner" at={rel(25.5, start)} />
        <Fact k="DIE IDEE" v="an Hunger und Kälte gewöhnt" at={rel(30.5, start)} />
      </div>
    </Card>
  );
};

const S_Build: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const a1 = rel(35.96, start);
  const a2 = rel(39.32, start);
  const a3 = rel(43.22, start);
  const bar = interpolate(frame, [a1, a1 + 45], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const x = interpolate(frame, [a3 + 6, a3 + 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <KenBurns src="replica.jpg" dur={600} from={1.3} to={1.4} position="50% 30%" filter="blur(14px) brightness(0.25)" />
      <div style={{position: 'absolute', left: 220, top: 170, opacity: fadeIn(frame, 0)}}>
        <Kicker>PROBLEM</Kicker>
        <div style={{fontFamily: SANS, fontSize: 52, color: C.ink, marginTop: 14, maxWidth: 1300}}>
          über das niemand laut spricht
        </div>
      </div>
      <div style={{position: 'absolute', left: 220, top: 380, opacity: fadeIn(frame, a1), width: 1480}}>
        <Kicker style={{fontSize: 24}}>BAUZEIT SPUTNIK 2</Kicker>
        <div style={{fontFamily: SANS, fontSize: 96, fontWeight: 700, color: C.ice}}>
          nur <Counter from={0} to={4} at={a1} dur={45} /> Wochen
        </div>
        <div style={{position: 'relative', height: 70, marginTop: 16}}>
          <div style={{position: 'absolute', top: 30, left: 0, width: '100%', height: 2, background: 'rgba(143,211,255,0.3)'}} />
          <div style={{position: 'absolute', top: 28, left: 0, width: `${bar * 100}%`, height: 6, background: C.ice}} />
          {Array.from({length: 31}, (_, i) => (
            <div key={i} style={{position: 'absolute', left: `${(i / 30) * 100}%`, top: 22, width: 2, height: i % 7 === 0 ? 20 : 10, background: 'rgba(143,211,255,0.5)'}} />
          ))}
          <div style={{position: 'absolute', left: 0, top: 48, fontFamily: MONO, fontSize: 22, color: C.dim}}>4. OKT · SPUTNIK 1</div>
          <div style={{position: 'absolute', right: 0, top: 48, fontFamily: MONO, fontSize: 22, color: C.ice}}>3. NOV · SPUTNIK 2</div>
        </div>
      </div>
      <div style={{position: 'absolute', left: 220, top: 650, opacity: fadeIn(frame, a2), fontFamily: SANS, fontSize: 44, color: C.ink}}>
        <span style={{fontFamily: MONO, fontSize: 18, letterSpacing: 5, color: C.ice, marginRight: 24}}>ZIEL</span>
        7. November 1957 · 40. Jahrestag der Revolution
      </div>
      <div style={{position: 'absolute', left: 220, top: 790, opacity: fadeIn(frame, a3), display: 'flex', alignItems: 'center', gap: 36}}>
        <svg width={90} height={90}>
          <line x1={10} y1={10} x2={10 + 70 * x} y2={10 + 70 * x} stroke={C.red} strokeWidth={10} strokeLinecap="round" />
          <line x1={80} y1={10} x2={80 - 70 * x} y2={10 + 70 * x} stroke={C.red} strokeWidth={10} strokeLinecap="round" />
        </svg>
        <div>
          <Kicker color={C.red} style={{fontSize: 24}}>RÜCKKEHR ZUR ERDE</Kicker>
          <div style={{fontFamily: SANS, fontSize: 70, fontWeight: 700, color: C.red}}>nicht vorgesehen</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const S_Doctor: React.FC<{start: number; d: number}> = ({start, d}) => {
  const frame = useCurrentFrame();
  const q = rel(57.2, start);
  const dim = interpolate(frame, [rel(58.7, start), d], [1, 0.35], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: dim}}>
      <KenBurns src="stamp-albania.jpg" dur={d} from={1.05} to={1.2} x={[-20, 10]} y={[0, 20]} filter="sepia(0.35) saturate(0.8) brightness(0.65)" />
      <LowerThird kicker="ARZT DES PROGRAMMS" title="Wladimir Jasdowski" at={rel(47.4, start)} out={rel(54.6, start)} />
      <div
        style={{
          position: 'absolute',
          left: 96,
          bottom: 130,
          opacity: fadeIn(frame, q, 16),
          fontFamily: 'Georgia, serif',
          fontStyle: 'italic',
          fontSize: 64,
          color: C.ink,
          textShadow: '0 2px 24px rgba(0,0,0,0.9)',
        }}
      >
        „ihr noch etwas Gutes tun“
      </div>
      <Credit text="Briefmarke Albanien 1962 · gemeinfrei" />
    </AbsoluteFill>
  );
};

const S_Launch: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const h = rel(62.5, start);
  const rate = (fr: number) => interpolate(fr, [h - 5, h + 60], [1.7, 4.0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <Card seed={21}>
      <div style={{position: 'absolute', left: 220, top: 190}}>
        <Kicker>START · 3. NOVEMBER 1957</Kicker>
        <div style={{opacity: fadeIn(frame, h), marginTop: 40}}>
          <Kicker style={{fontSize: 24}} color={C.dim}>
            HERZFREQUENZ
          </Kicker>
          <div style={{fontFamily: SANS, fontSize: 120, fontWeight: 700, color: C.ink}}>
            <Counter from={103} to={240} at={h} dur={60} /> <span style={{fontSize: 48, color: C.dim}}>Schläge/min</span>
          </div>
        </div>
      </div>
      <Ecg rate={rate} y={800} color={C.red} />
    </Card>
  );
};

export const S_Orbit: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const stuck = rel(67.34, start);
  const temp = rel(73.0, start);
  const ang = frame / 70;
  const cx = 760;
  const cy = 560;
  const rx = 470;
  const ry = 210;
  const sx = cx + rx * Math.cos(ang);
  const sy = cy + ry * Math.sin(ang) * 1 - 30 * Math.cos(ang);
  const behind = Math.sin(ang) < -0.1 && Math.abs(sx - cx) < 260;
  const T = interpolate(frame, [temp, temp + 70], [15, 41], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const tCol = T > 30 ? C.red : C.ice;
  return (
    <Card seed={31}>
      <svg width={1920} height={1080} style={{position: 'absolute'}}>
        <defs>
          <radialGradient id="earth" cx="40%" cy="35%" r="70%">
            <stop offset="0%" stopColor="#2b6ea8" />
            <stop offset="60%" stopColor="#0f2f55" />
            <stop offset="100%" stopColor="#061325" />
          </radialGradient>
        </defs>
        <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="rgba(143,211,255,0.35)" strokeWidth={2} strokeDasharray="8 10" />
        <circle cx={cx} cy={cy} r={250} fill="url(#earth)" />
        <circle cx={cx} cy={cy} r={262} fill="none" stroke="rgba(143,211,255,0.18)" strokeWidth={16} />
        <circle cx={cx} cy={cy} r={253} fill="none" stroke="rgba(170,225,255,0.55)" strokeWidth={3} />
        {!behind && (
          <g>
            <circle cx={sx} cy={sy} r={10} fill={C.ink} />
            {frame >= stuck && (
              <g opacity={fadeIn(frame, stuck)}>
                <rect x={sx + 12} y={sy - 9} width={70} height={18} fill={C.red} />
                <text x={sx + 12} y={sy - 22} fill={C.red} fontFamily="Menlo" fontSize={22}>BLOK A</text>
              </g>
            )}
          </g>
        )}
      </svg>
      <div style={{position: 'absolute', left: 120, top: 110}}>
        <Kicker>UMLAUFBAHN ERREICHT</Kicker>
      </div>
      <div style={{position: 'absolute', left: 120, bottom: 110, opacity: fadeIn(frame, stuck)}}>
        <Kicker color={C.red} style={{fontSize: 24}}>FEHLER</Kicker>
        <div style={{fontFamily: SANS, fontSize: 48, color: C.ink, marginTop: 8}}>Raketenstufe trennt sich nicht ab</div>
      </div>
      <div style={{position: 'absolute', right: 180, top: 230, opacity: fadeIn(frame, temp), textAlign: 'center'}}>
        <Kicker style={{fontSize: 24}}>KABINE</Kicker>
        <div style={{width: 60, height: 460, margin: '24px auto', border: `3px solid ${tCol}`, borderRadius: 30, position: 'relative', overflow: 'hidden'}}>
          <div
            style={{
              position: 'absolute',
              bottom: 0,
              width: '100%',
              height: `${((T - 0) / 45) * 100}%`,
              background: tCol,
              opacity: 0.85,
            }}
          />
        </div>
        <div style={{fontFamily: SANS, fontSize: 88, fontWeight: 700, color: tCol}}>
          {T >= 40.5 ? 'über 40' : Math.round(T)} °C
        </div>
      </div>
    </Card>
  );
};

export const S_Flat: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const flat = rel(76.7, start);
  return (
    <Card seed={41}>
      <div style={{position: 'absolute', left: 220, top: 230}}>
        <Kicker color={C.dim}>NACH WENIGEN STUNDEN</Kicker>
        <div style={{fontFamily: SANS, fontSize: 96, fontWeight: 700, color: C.ink, marginTop: 20, opacity: fadeIn(frame, flat + 62)}}>
          keine Lebenszeichen
        </div>
      </div>
      <Ecg rate={() => 3.2} flatAt={flat} color={C.red} y={760} />
    </Card>
  );
};

const S_Official: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const stamp = rel(85.58, start);
  const s = interpolate(frame, [stamp, stamp + 6], [2.2, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <Card seed={51}>
      <div
        style={{
          position: 'absolute',
          left: 380,
          top: 230,
          width: 1160,
          padding: '70px 80px',
          background: '#e9e4d8',
          color: '#1c1c1c',
          boxShadow: '0 40px 100px rgba(0,0,0,0.7)',
          transform: 'rotate(-1.2deg)',
          opacity: fadeIn(frame, 0),
        }}
      >
        <div style={{fontFamily: MONO, fontSize: 20, letterSpacing: 5, color: '#555'}}>OFFIZIELLE VERSION · 1957</div>
        <div style={{fontFamily: 'Georgia, serif', fontSize: 64, lineHeight: 1.25, marginTop: 30}}>
          „Laika lebte eine Woche
          <br />
          und schlief schmerzlos ein.“
        </div>
        {frame >= stamp && (
          <div
            style={{
              position: 'absolute',
              right: -40,
              top: -50,
              transform: `rotate(-12deg) scale(${s})`,
              border: `8px solid ${C.red}`,
              color: C.red,
              fontFamily: SANS,
              fontWeight: 800,
              fontSize: 90,
              padding: '6px 30px',
              letterSpacing: 8,
            }}
          >
            FALSCH
          </div>
        )}
      </div>
    </Card>
  );
};

const S_Truth: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const big = rel(91.98, start);
  return (
    <Card seed={61}>
      <LowerThird kicker="WELTRAUMKONGRESS HOUSTON · 2002" title="Dimitri Malaschenkow" at={rel(89.9, start)} />
      <div style={{position: 'absolute', left: 220, top: 200}}>
        <Kicker style={{fontSize: 24}}>NACH</Kicker>
        <div style={{fontFamily: SANS, fontSize: 120, fontWeight: 700, color: C.ice}}>
          <Counter from={44} to={45} at={0} dur={10} /> Jahren
        </div>
      </div>
      <div style={{position: 'absolute', left: 220, top: 500, opacity: fadeIn(frame, big)}}>
        <Kicker color={C.red} style={{fontSize: 24}}>TODESURSACHE</Kicker>
        <div style={{fontFamily: SANS, fontSize: 92, fontWeight: 700, color: C.ink}}>Hitze und Stress</div>
        <div style={{fontFamily: SANS, fontSize: 48, color: C.dim, marginTop: 10, opacity: fadeIn(frame, big + 40)}}>
          wahrscheinlich 5 bis 7 Stunden nach dem Start
        </div>
      </div>
    </Card>
  );
};

const S_Sky: React.FC<{start: number; d: number}> = ({start, d}) => {
  const frame = useCurrentFrame();
  const c2 = rel(102.26, start);
  return (
    <>
      <KenBurns src="sputnik2-sky-1958.jpg" dur={d} from={1.05} to={1.25} filter="grayscale(1) contrast(1.15)" />
      <LowerThird kicker="SPUTNIK 2 ÜBER FLORIDA" title="März 1958" at={4} />
      <div style={{position: 'absolute', right: 140, top: 160, textAlign: 'right'}}>
        <div style={{opacity: fadeIn(frame, 8)}}>
          <Kicker style={{fontSize: 24}}>IM ORBIT</Kicker>
          <div style={{fontFamily: SANS, fontSize: 96, fontWeight: 700, color: C.ink}}>
            <Counter from={0} to={162} at={8} dur={40} /> Tage
          </div>
        </div>
        <div style={{opacity: fadeIn(frame, c2), marginTop: 20}}>
          <Kicker style={{fontSize: 24}}>ERDUMRUNDUNGEN</Kicker>
          <div style={{fontFamily: SANS, fontSize: 96, fontWeight: 700, color: C.ice}}>
            <Counter from={0} to={2570} at={c2} dur={18} />
          </div>
        </div>
      </div>
      <Credit text="Foto: U.S. Air Force, Patrick AFB · gemeinfrei" />
    </>
  );
};

const S_Burn: React.FC<{d: number}> = ({d}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [10, d - 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <>
      <Card seed={91}>
        <svg width={1920} height={1080} style={{position: 'absolute'}}>
          <defs>
            <radialGradient id="limb" cx="50%" cy="0%" r="60%">
              <stop offset="0%" stopColor="#1d4f80" />
              <stop offset="100%" stopColor="#050b16" />
            </radialGradient>
          </defs>
          <circle cx={960} cy={2600} r={1900} fill="url(#limb)" />
          <circle cx={960} cy={2600} r={1912} fill="none" stroke="rgba(143,211,255,0.35)" strokeWidth={14} />
        </svg>
      </Card>
      <svg width={1920} height={1080} style={{position: 'absolute'}}>
        <defs>
          <linearGradient id="streak" x1="0" x2="1">
            <stop offset="0" stopColor="#ffb36b" stopOpacity={0} />
            <stop offset="1" stopColor="#fff4e0" stopOpacity={1} />
          </linearGradient>
        </defs>
        <line x1={200 + 1300 * p - 380} y1={260 + 260 * p - 76} x2={200 + 1300 * p} y2={260 + 260 * p} stroke="url(#streak)" strokeWidth={6} />
      </svg>
      <LowerThird kicker="14. APRIL 1958" title="verglüht" at={6} />
    </>
  );
};

const S_Quote: React.FC<{start: number}> = ({start}) => {
  const frame = useCurrentFrame();
  const qa = rel(111.6, start);
  return (
    <Card seed={71}>
      <div style={{position: 'absolute', left: 240, top: 250, width: 1440}}>
        <div style={{fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: 66, lineHeight: 1.3, color: C.ink, opacity: fadeIn(frame, qa, 18)}}>
          „Wir haben aus dieser Mission nicht genug gelernt, um den Tod des Hundes zu rechtfertigen.“
        </div>
        <div style={{position: 'absolute', top: 380, display: 'flex', alignItems: 'center', gap: 14, opacity: fadeIn(frame, 6)}}>
          <div style={{width: 4, height: 22, background: C.ice}} />
          <div style={{fontFamily: MONO, fontSize: 22, letterSpacing: 5, color: C.ice}}>OLEG GASENKO · 1998</div>
        </div>
      </div>
    </Card>
  );
};

const S_Anniv: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Card seed={81}>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
        <Kicker style={{opacity: fadeIn(frame, 4)}}>3. NOVEMBER 2027</Kicker>
        <div style={{fontFamily: SANS, fontSize: 200, fontWeight: 700, color: C.ink, opacity: fadeIn(frame, 10)}}>
          <Counter from={0} to={70} at={10} dur={50} /> Jahre
        </div>
      </AbsoluteFill>
    </Card>
  );
};

const S_End: React.FC<{start: number; d: number}> = ({start, d}) => {
  const frame = useCurrentFrame();
  const out = interpolate(frame, [d - 40, d], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: out}}>
      <KenBurns src="stamp-romania.jpg" dur={d} from={1.1} to={1.25} x={[-40, -70]} y={[0, 10]} filter="saturate(0.6) brightness(0.7)" />
      <div
        style={{
          position: 'absolute',
          left: 96,
          bottom: 130,
          opacity: fadeIn(frame, rel(125.98, start), 20),
          fontFamily: SANS,
          fontSize: 60,
          fontWeight: 600,
          color: C.ink,
          textShadow: '0 2px 24px rgba(0,0,0,0.9)',
        }}
      >
        Sie wusste nie, wo sie war.
      </div>
    </AbsoluteFill>
  );
};

// ---------- timeline ----------
type Sc = {t0: number; t1: number; render: (start: number, d: number) => React.ReactNode};
const SCENES: Sc[] = [
  {t0: 0, t1: 2.7, render: (_s, d) => <S_Baikonur d={d} />},
  {t0: 2.7, t1: 6.3, render: (_s, d) => <S_Rocket d={d} />},
  {t0: 6.3, t1: 8.2, render: (_s, d) => <S_Stamp d={d} />},
  {t0: 8.2, t1: 13.3, render: (s) => <S_Report start={s} />},
  {t0: 13.3, t1: 18.1, render: (s) => <S_Title start={s} />},
  {t0: 18.1, t1: 32.0, render: (s, d) => <S_Profile start={s} d={d} />},
  {t0: 32.0, t1: 46.4, render: (s) => <S_Build start={s} />},
  {t0: 46.4, t1: 60.56, render: (s, d) => <S_Doctor start={s} d={d} />},
  {t0: 60.56, t1: 65.3, render: (s) => <S_Launch start={s} />},
  {t0: 65.3, t1: 76.6, render: (s) => <S_Orbit start={s} />},
  {t0: 76.6, t1: 80.2, render: (s) => <S_Flat start={s} />},
  {t0: 80.2, t1: 88.3, render: (s) => <S_Official start={s} />},
  {t0: 88.3, t1: 97.5, render: (s) => <S_Truth start={s} />},
  {t0: 97.5, t1: 104.3, render: (s, d) => <S_Sky start={s} d={d} />},
  {t0: 104.3, t1: 107.4, render: (_s, d) => <S_Burn d={d} />},
  {t0: 107.4, t1: 116.95, render: (s) => <S_Quote start={s} />},
  {t0: 116.95, t1: 122.7, render: () => <S_Anniv />},
  {t0: 122.7, t1: 999, render: (s, d) => <S_End start={s} d={d} />},
];

export const Laika: React.FC = () => {
  return (
    <AbsoluteFill style={{background: C.bg}}>
      {SCENES.map((sc, i) => {
        const from = f(sc.t0);
        const to = sc.t1 >= 999 ? TOTAL_FRAMES : f(sc.t1);
        const d = to - from;
        // 8-frame crossfade: each scene starts slightly earlier than the cut and fades in
        return (
          <Sequence key={i} from={from} durationInFrames={d}>
            <FadeWrap first={i === 0}>{sc.render(sc.t0, d)}</FadeWrap>
          </Sequence>
        );
      })}
      <Grain />
      {/* channel mark (neutral, pilot) */}
      <Audio src={staticFile('voice.wav')} />
      <Audio
        src={staticFile('music.wav')}
        volume={(fr) => interpolate(fr, [f(58), f(61), f(76), f(80), f(107), f(110)], [0.3, 0.5, 0.5, 0.3, 0.3, 0.22], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}
      />
      <Sequence from={f(13.3) - 6}>
        <Audio src={staticFile('whoosh.wav')} volume={0.28} />
      </Sequence>
      <Sequence from={f(60.56) - 10}>
        <Audio src={staticFile('whoosh.wav')} volume={0.35} />
      </Sequence>
      <Sequence from={f(62.7)}>
        <Audio src={staticFile('heartbeat.wav')} volume={0.9} />
      </Sequence>
      <Sequence from={f(77.0)}>
        <Audio src={staticFile('flatline.wav')} volume={0.45} />
      </Sequence>
      <Sequence from={f(85.58) + 4}>
        <Audio src={staticFile('stamp.wav')} volume={0.9} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const FadeWrap: React.FC<{children: React.ReactNode; first: boolean}> = ({children, first}) => {
  const frame = useCurrentFrame();
  const o = first ? 1 : interpolate(frame, [0, 5], [0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};
