import React from 'react';
import {Composition} from 'remotion';
import {RagRetrieval} from './RagRetrieval';

export const Root: React.FC = () => (
  <Composition
    id="RagRetrieval"
    component={RagRetrieval}
    durationInFrames={480}
    fps={24}
    width={1080}
    height={1920}
  />
);
