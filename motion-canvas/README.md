# Motion Canvas explainer workspace

An authored-scene renderer for technical explanations. An opt-in, dry-run-only hook can render its RAG pilot as a separate artifact from the existing Python output; the normal Python renderer remains unchanged and authoritative.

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

## Export the preview

The cloud workflow can render the scene with the `motion_canvas_preview` checkbox when **Dry run (render only, nothing uploaded)** is selected. It creates a separate `AInation_motion-canvas_<episode>_preview.mp4` artifact. This preview is not uploaded and does not replace the Python-rendered MP4.

For a local render from the repository root:

```sh
cd motion-canvas
npm ci
npx playwright install chromium
cd ..
python pipeline/motion_canvas_preview.py out/AInation_motion-canvas-preview.mp4
```

The runner exports portrait 1080×1920 at 30 fps using the **Video (FFmpeg)** exporter.

## Integration status

The pilot has rendered successfully as a 16.534-second, silent 1080×1920 clip; seven story beats were reviewed at phone size. It is not narration-synchronized and is not a production renderer. Review the optional workflow artifact against the Python output, then add timing, narration, and caption synchronization before considering production integration.
