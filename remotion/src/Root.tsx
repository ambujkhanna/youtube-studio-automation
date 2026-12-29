import React from "react";
import {Composition} from "remotion";
import {RagEvidence, RagEvidenceProps} from "./RagEvidence";

const defaults: RagEvidenceProps = {
  episode: {title: "RAG in Practice", lines: []},
  timing: {duration: 64, lines: []},
};

export const Root: React.FC = () => (
  <Composition
    id="RagEvidence"
    component={RagEvidence}
    width={1920}
    height={1080}
    fps={24}
    durationInFrames={64 * 24}
    defaultProps={defaults}
    calculateMetadata={({props}) => ({
      durationInFrames: Math.max(1, Math.ceil(Number(props.timing.duration || 64) * 24)),
    })}
  />
);
