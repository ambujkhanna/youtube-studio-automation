# Technical architecture visuals (AInation)

**Added:** 2026-12-09. The reusable \`architecture\` scene renders 2–5 labelled components as a connected horizontal pipeline. It supports icons, concise technical details, progressive component reveals, directional connectors and animated data packets.

Example:
\`\`\`json
{"type":"architecture","title":"RAG · KNOWLEDGE INGESTION","caption":"OFFLINE INDEXING","items":[
 {"label":"Documents","detail":"PDF · web · files","icon":"📄","cue":"documents"},
 {"label":"Chunking","detail":"small passages","icon":"🧩","cue":"chunk"},
 {"label":"Embeddings","detail":"vectors + metadata","icon":"🧠","cue":"embedding"},
 {"label":"Vector store","detail":"indexed chunks","icon":"🗄️","cue":"vector"}]}
\`\`\`

For Retrieval-Augmented Generation, the automatic planner selects two separate views:
- Offline indexing: source documents → parsing/chunking → embeddings → vector store.
- Online retrieval: user query → query embedding → top-K retrieval → LLM with retrieved context.

The planner is deterministic and recognises RAG-related narration keywords; it is not unrestricted semantic diagram generation. For other topics, author an explicit \`architecture\` board in episode JSON. The current renderer is a single horizontal flow, not a multi-lane UML or distributed-systems canvas. Keep labels and detail concise for mobile legibility.

Technical accuracy: the retriever supplies relevant chunks; the language model generates the response using those chunks as context. RAG can improve grounding but does not guarantee correctness.
