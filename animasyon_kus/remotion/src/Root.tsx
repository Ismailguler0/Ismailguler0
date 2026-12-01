import React from 'react';
import {Composition} from 'remotion';
import {KusMerhaba} from './KusMerhaba';
export const Root: React.FC = () => (
  <Composition id="KusMerhaba" component={KusMerhaba} durationInFrames={195} fps={30} width={1080} height={1920} />
);
