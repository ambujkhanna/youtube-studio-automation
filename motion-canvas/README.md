# Motion Canvas explainer workspace

A separate, authored-scene renderer for technical explanations. It sits beside the existing Python pipeline; generated diagrams and current render behavior are unchanged until an explicit integration step is implemented.

## Requirements

- Node.js 20 or newer
- npm

## Start the editor

```sh
cd motion-canvas
npm ci
npm run serve
```

Open the local Vite URL printed by the command. The starter scene is `src/scenes/rag-overview.tsx` and shows a deliberately small, readable three-step RAG explanation. Use it as a reference for scene composition, not as an automatically selected production scene.

## Export video

Use the Motion Canvas editor's **Video Settings** panel and select the **Video (FFmpeg)** exporter. `@motion-canvas/ffmpeg` is configured in `vite.config.ts` and supplies FFmpeg for export.

## Integration status

This is an isolated pilot workspace. The existing Python pipeline does not call it yet. Before integrating, define a scene input contract (script segment, narration timing, and approved labels), then render a sample and review legibility and timing before routing any production video through it.
