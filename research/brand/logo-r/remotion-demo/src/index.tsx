import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Demo} from './Demo';
import {LogoIdent} from './LogoIdent';

const Root: React.FC = () => (
  <>
    <Composition id="LogoDemo" component={Demo} fps={30} width={1920} height={1080} durationInFrames={300} />
    <Composition id="LogoIdent" component={LogoIdent} fps={30} width={1920} height={1080} durationInFrames={48} />
  </>
);
registerRoot(Root);
