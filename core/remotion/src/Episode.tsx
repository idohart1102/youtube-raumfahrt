// Composition "Episode": dựng hình cả tập từ episode.json (xem types.ts). Không có tiếng.
// Thứ tự lớp: cảnh -> nhãn -> tên chương -> thẻ -> lời trích -> phụ đề tiếng gốc -> màn nguồn -> hạt phim.
// Từ endscreen.start tới hết: không chữ, không lớp phủ nào (chỉ tối nhẹ viền), để gắn màn hình kết lúc đăng.
// [logo] Ngoại lệ: logo R góc phải trên hiện liên tục cả video, kể cả hook, tên chương, màn nguồn, end screen (Sếp sửa 2026-12-06).
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import type {Episode as EpisodeProps} from './types';
import {C, clamp, toFrame} from './theme';
import {useFonts} from './fonts';
import {applySkin} from './skins';
import {Grain, Vignette} from './components/Fx';
import {SceneView} from './components/Scenes';
import {CornerLabels, KiLabel} from './components/Labels';
import {ChapterTitle} from './components/ChapterTitle';
import {CardView} from './components/CardView';
import {OTonSub} from './components/OTonSub';
import {Quote} from './components/Quote';
import {Sources} from './components/Sources';
import {LogoBug} from './components/LogoBug'; // [logo]

export const CHAPTER_TITLE_DUR = 3.2;

export const Episode: React.FC<EpisodeProps> = (ep) => {
  const skin = applySkin(ep.skin); // phải chạy trước khi vẽ lớp con
  useFonts();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const F = (s: number) => toFrame(s, fps);
  const endF = F(ep.endscreen?.start ?? ep.duration);

  // Khoảng [start, start+dur) đổi ra khung, cắt ở đầu màn hình kết; null nếu rỗng
  const span = (start: number, dur: number) => {
    const a = F(start);
    const b = Math.min(F(start + dur), endF);
    return b > a ? {from: a, durationInFrames: b - a} : null;
  };

  const inOTon = ep.otons.some((o) => frame >= F(o.start) && frame < F(o.start + o.dur));
  const scene = frame < endF ? ep.scenes.find((s) => frame >= F(s.start) && frame < F(s.end)) : undefined;
  const corner: string[] = [];
  if (ep.legacySymbolbild && scene?.label === 'symbolbild') corner.push('Symbolbild'); // chỉ E001
  if (scene?.caption) corner.push(scene.caption);
  const endDark = interpolate(frame, [endF, endF + 12], [0, 1], clamp);

  return (
    <AbsoluteFill style={{background: C.bg}}>
      {ep.scenes.map((s) => {
        const a = F(s.start);
        const d = F(s.end) - a;
        if (d <= 0) return null;
        return (
          <Sequence key={s.id} from={a} durationInFrames={d} name={`${s.id} ${s.kind}`}>
            <SceneView scene={s} d={d} startFrame={a} />
          </Sequence>
        );
      })}

      {endDark > 0 ? (
        <AbsoluteFill style={{opacity: endDark}}>
          <Vignette k={0.75} inner={35} />
        </AbsoluteFill>
      ) : null}

      {ep.legacyAiLabel && scene?.label === 'ki' ? <KiLabel /> : null}
      <CornerLabels lines={corner} top={inOTon} />

      {ep.chapters.map((c) => {
        const sp = span(c.start, c.titleDur ?? CHAPTER_TITLE_DUR);
        return sp ? (
          <Sequence key={c.id} {...sp} name={`Kapitel ${c.num}`}>
            <ChapterTitle num={c.num} title={c.title} d={sp.durationInFrames} />
          </Sequence>
        ) : null;
      })}

      {ep.cards.map((c, i) => {
        const sp = span(c.at, c.dur);
        return sp ? (
          <Sequence key={`card${i}`} {...sp} name={`Karte ${i + 1}`}>
            <CardView card={c} d={sp.durationInFrames} />
          </Sequence>
        ) : null;
      })}

      {(ep.quotes ?? []).map((q, i) => {
        const sp = span(q.start, q.dur);
        return sp ? (
          <Sequence key={`q${i}`} {...sp} name={`Zitat ${i + 1}`}>
            <Quote text={q.text} who={q.who} d={sp.durationInFrames} />
          </Sequence>
        ) : null;
      })}

      {ep.otons.map((o, i) => {
        const sp = span(o.start, o.dur);
        return sp ? (
          <Sequence key={`o${i}`} {...sp} name={`O-Ton ${i + 1}`}>
            <OTonSub sub={o.sub} who={o.who} d={sp.durationInFrames} />
          </Sequence>
        ) : null;
      })}

      {ep.sources
        ? (() => {
            const sp = span(ep.sources.start, ep.sources.dur);
            return sp ? (
              <Sequence {...sp} name="Quellen">
                <Sources lines={ep.sources.lines} d={sp.durationInFrames} />
              </Sequence>
            ) : null;
          })()
        : null}

      {ep.logo && skin.logo ? <LogoBug plan={ep.logo} cfg={skin.logo} /> : null /* [logo] logo góc phải trên, dưới lớp hạt phim */}
      {/* minh họa không hạt phim (craft-playbook.md B.4: rõ là đồ họa, không giả phim thật) */}
      <Grain opacity={scene?.kind === 'illus' ? 0 : ep.grain ?? skin.grain} seed={scene ? frame - F(scene.start) : frame - endF} />
    </AbsoluteFill>
  );
};
