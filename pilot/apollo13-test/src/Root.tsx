import React from 'react';
import {Composition} from 'remotion';
import {Apollo13Test, FPS, TOTAL} from './Test';

export const Root: React.FC = () => (
  <>
    {(['A', 'B', 'C', 'B2'] as const).map((v) => (
      <Composition key={v} id={`Apollo13${v}`} component={Apollo13Test} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080}
        defaultProps={{variant: v, music: undefined as string | undefined, musicGainDb: -18}} />
    ))}
  </>
);
