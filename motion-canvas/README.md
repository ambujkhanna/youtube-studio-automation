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

Open the local Vite URL printed by the command. The pilot scene is `src/scenes/rag-overview.tsx`. It tells one evidence-led RAG example through seven staged app-like screens: source, question, retrieval, selected passage, model context, cited answer, and retrieval caveat. It targets a portrait 1080×1920 composition.

## Export video

Set the project/output to portrait 1080×1920 in the Motion Canvas **Video Settings** panel, then select the **Video (FFmpeg)** exporter. `@motion-canvas/ffmpeg` is configured in `vite.config.ts` and supplies FFmpeg for export.

## Integration status

This is an isolated, not-yet-render-validated pilot. The existing Python pipeline does not call it. Render against `scripts/what-is-rag-evidence.txt`, inspect the complete video at phone size, and fix visible issues before defining an integration contract or routing production videos through it.
