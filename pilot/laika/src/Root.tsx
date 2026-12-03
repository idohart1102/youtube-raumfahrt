import React from 'react';
import {Composition} from 'remotion';
import {Laika, TOTAL_FRAMES} from './Laika';
import {LaikaV4} from './LaikaV4';

export const Root: React.FC = () => (
  <>
    <Composition id="Laika" component={Laika} durationInFrames={TOTAL_FRAMES} fps={30} width={1920} height={1080} />
    <Composition id="LaikaV4" component={LaikaV4} durationInFrames={TOTAL_FRAMES} fps={30} width={1920} height={1080} />
  </>
);
