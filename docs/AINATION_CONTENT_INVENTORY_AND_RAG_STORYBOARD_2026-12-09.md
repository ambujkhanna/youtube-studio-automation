# AInation Content Inventory & First Technical Series

**Audit date:** 2026-12-09 (Asia/Kolkata)  
**Branch:** `feature/aination-editorial-foundation`  
**Scope inspected:** `episodes/ep001–ep048`, `long/L01–L08`, and the custom `scripts/` library.  
**Purpose:** identify overlap, reusable foundations and gaps against the professional engineering positioning. This is an editorial inventory, not a claim that every existing episode is fact-checked or production-approved.

## 1. Executive assessment

The current library is useful as a broad AI-literacy foundation, but it is not yet a coherent professional engineering curriculum. Much of the numbered Shorts library is consumer-facing, safety-oriented or introductory. The long-form library repeats several of those themes at greater length. The custom scripts folder is the strongest starting point for the new direction: it already contains a compact technical sequence spanning tokens, context windows, LLMs, inference, embeddings, APIs, RAG, fine-tuning, vector databases, chunking, tool calling, evaluation, MCP and agents.

**Key editorial decision:** do not discard the existing catalogue or simply relabel it as professional content. Preserve evergreen consumer explainers as a separate legacy/library stream; selectively deepen technical topics where they already exist; build the new engineering series around mechanisms, architecture, implementation choices, trade-offs, failure modes and operational considerations.

### Main issues found

1. **Repeated topics:** AI hallucinations (ep003, L02, custom script 13); deepfakes (ep006, L03); privacy (ep005, ep020, ep023, L04); ChatGPT/LLM basics (ep004, L01, custom LLM script); context/long-chat memory (ep019 and ep026, plus context-window script); RAG/PDF reading (ep028 and custom RAG scripts); agents (ep029 and custom agent script); tokenization appears in L01 and multiple custom scripts.
2. **Depth mismatch:** many numbered episodes explain what a tool or concept is, but do not show component boundaries, data/control flow, design alternatives, or operational failure modes.
3. **Existing scripts are short dialogue scripts:** they are a useful content source, not a production-ready technical storyboard. The old format is retained for compatibility.
4. **Long-form library is mostly expanded general-audience explainers:** only L05 (how AI learns) is close to a technical foundation, and it still needs review against the professional-depth rubric.
5. **Research provenance:** the episode JSON and script files inspected do not provide a consistent claim-to-source evidence register. Source mapping must be added to new technical packages before rendering.

## 2. Numbered Shorts inventory (ep001–ep048)

Disposition definitions:
- **Keep/library:** useful evergreen material, but not necessarily part of the new engineering series.
- **Deepen:** strong topic for professional engineering treatment; current episode is an introductory baseline, not sufficient as the final treatment.
- **Combine/retire duplicate:** avoid another standalone treatment unless it has a clearly different technical learning outcome.
- **Reframe:** retain only if rewritten around architecture, implementation or engineering practice.

| ID | Existing title | Initial disposition | Reason / suggested direction |
|---|---|---|---|
| ep001 | AI Agent vs Chatbot Explained | Reframe | Foundation for agent architecture; distinguish tool access, state, control loop and autonomy boundaries. |
| ep002 | Why AI Gives Useless Answers | Keep/library | Consumer prompting topic; possible future developer-facing prompt/context design, but not the same episode. |
| ep003 | Why AI Makes Things Up | Combine/retire duplicate | Overlaps L02 and custom hallucination script; replace future treatment with evaluation, grounding and failure analysis. |
| ep004 | How Does ChatGPT Actually Work? | Deepen | Core LLM foundations; separate tokenizer, transformer, inference and decoding into a proper learning path. |
| ep005 | What Not to Tell AI | Keep/library | General privacy advice; technical successor should cover data flow, retention, tenant isolation and enterprise controls. |
| ep006 | How to Spot a Deepfake | Keep/library | Consumer detection/safety; not a priority for the engineering curriculum. |
| ep007 | How AI Makes Pictures From Words | Deepen | Potential technical treatment of diffusion/image generation pipeline, conditioning and inference. |
| ep008 | 3 Smart Ways to Use AI Every Day | Keep/library | Consumer productivity; outside the new core positioning. |
| ep009 | What Is Machine Learning? | Deepen | Useful prerequisite; explain training objective, data split, loss, optimization and generalization. |
| ep010 | AI vs Automation: What's the Difference? | Keep/library | Broad introductory distinction; future enterprise automation architecture may be a separate treatment. |
| ep011 | What Is a Neural Network? | Deepen | Technical foundation: layers, parameters, activations, loss and gradient-based learning. |
| ep012 | How Voice Assistants Understand You | Deepen | Could become a systems walkthrough: audio capture, ASR, intent/LLM, tools and speech synthesis. |
| ep013 | Can AI Write Code? | Reframe | Developer workflow: context, repository retrieval, code generation, tests, review and security. |
| ep014 | AI and Homework: Help or Cheating? | Keep/library | Education/consumer topic; not core engineering curriculum. |
| ep015 | Why AI Can Be Unfair (AI Bias) | Reframe | Technical treatment of data, measurement, subgroup evaluation and mitigation. |
| ep016 | Why YouTube Knows What You Like | Reframe | Recommendation systems: candidate generation, ranking, feedback loops and evaluation. |
| ep017 | AI Scam Messages: How to Spot Them | Keep/library | Consumer safety; enterprise security can be a distinct future series. |
| ep018 | What Is Generative AI? | Deepen | Foundation; distinguish model families, training/inference and generation mechanisms. |
| ep019 | Why AI Forgets Long Chats | Combine/retire duplicate | Overlaps ep026 and context-window script; one accurate treatment should distinguish context limits from product memory. |
| ep020 | 5 Things You Should Never Upload to AI | Combine/retire duplicate | Overlaps ep005, ep023 and L04; preserve as consumer safety content. |
| ep021 | Can AI Recognise a Fake Voice? | Keep/library | Consumer safety; technical successor could explain audio deepfake detection and threat models. |
| ep022 | Can AI Work Without Internet? | Deepen | Local inference: model files, runtime, hardware, quantization, privacy and performance trade-offs. |
| ep023 | Does ChatGPT Remember Everything You Say? | Combine/retire duplicate | Overlaps privacy and memory topics; don't conflate chat history, context and product memory. |
| ep024 | Can AI Create a Fake Video of You? | Keep/library | Consumer deepfake safety. |
| ep025 | ChatGPT vs Google Search: Which Should You Use? | Keep/library | Consumer comparison; not a priority for engineering series. |
| ep026 | How to Keep AI on Track in a Long Project | Combine/retire duplicate | Overlaps ep019; future developer treatment should cover context management, summarization and retrieval. |
| ep027 | Can AI Get a Simple Maths Question Wrong? | Reframe | Technical angle: tool use, symbolic computation, verification and evaluation. |
| ep028 | Can AI Read a PDF and Answer Your Questions? | Deepen | Strong bridge to document processing and RAG; avoid repeating the existing shallow RAG definition. |
| ep029 | What Are AI Agents and Can They Work for You? | Deepen | Agent loop, planning, tool calling, state, permissions, failure recovery and human approval. |
| ep030 | How AI Translation Works | Reframe | Potential systems topic: multilingual models, tokenization, decoding and evaluation. |
| ep031 | Will AI Take My Job? | Keep/library | Broad workforce discussion; outside core technical curriculum. |
| ep032 | What Is AGI? (And Is It Here?) | Keep/library | Conceptual discussion; lower priority than build/operate engineering topics. |
| ep033 | Does AI Use a Lot of Energy? | Reframe | Technical systems topic: training vs inference, hardware utilization, serving efficiency and measurement boundaries. |
| ep034 | Robots vs AI: What's the Difference? | Keep/library | Introductory distinction; robotics stack may be a later specialist series. |
| ep035 | How Self-Driving Cars See the Road | Deepen | Strong visual systems topic: sensors, perception, fusion, prediction, planning and safety boundaries. |
| ep036 | AI in Healthcare: What It Can (and Can't) Do | Reframe | If revisited, cover clinical workflow integration, validation, privacy, oversight and deployment risk. |
| ep037 | How AI Makes Your Phone Photos Better | Reframe | Computational photography pipeline and on-device inference; specialist but concrete. |
| ep038 | The AI You Use Every Day: Spam Filters | Deepen | Useful applied ML case: features, classification, thresholds, feedback and false positives. |
| ep039 | Why AI Gives Different Answers Each Time | Deepen | Technical follow-up on sampling/decoding; avoid repeating temperature alone. |
| ep040 | The Prompt Trick: Let AI Ask You Questions | Keep/library | Prompting tip; could be reframed as interactive clarification and requirements elicitation. |
| ep041 | How to Learn a Language With AI | Keep/library | Consumer productivity. |
| ep042 | How AI Reads Text in Photos | Deepen | OCR/document vision pipeline; detection, recognition, layout and confidence/error handling. |
| ep043 | Simple AI Rules for Families | Keep/library | Family safety; outside core engineering series. |
| ep044 | Using AI for Your Job Search (the Right Way) | Keep/library | Consumer productivity. |
| ep045 | How Face Unlock Works | Deepen | Computer vision/biometrics, representation, matching thresholds, liveness and privacy. |
| ep046 | AI Travel Planning | Keep/library | Consumer productivity. |
| ep047 | AI Glossary: 5 Words | Combine/repackage | Glossary is derivative; use as a reference/recap only after the concepts are taught. |
| ep048 | How AI Helps People With Disabilities | Reframe | Technical accessibility systems: ASR, vision-language models, assistive interfaces and reliability. |

## 3. Long-form inventory (L01–L08)

| ID | Existing title | Initial disposition | Reason / suggested direction |
|---|---|---|---|
| L01 | How ChatGPT-Style AI Works: Tokens, Training & Next-Word Guessing | Deepen/restructure | Core foundation, but split into a coherent LLM architecture course rather than treating all internals in one simple explainer. |
| L02 | Why AI Makes Things Up (and How to Catch It) | Keep/library; combine duplicate | Overlaps ep003 and custom hallucination script; preserve as general explainer. |
| L03 | How to Spot a Deepfake: Clues, Source Checks & Fake Voice Calls | Keep/library | Consumer safety. |
| L04 | What Not to Tell AI: Privacy Rules for Chatbots (Family Guide) | Keep/library; combine duplicate | Consumer privacy; enterprise data security deserves a separate technical treatment. |
| L05 | How AI Learns: Neural Networks and Training, Explained Simply | Deepen | Best existing foundation for technical learning; audit for technical accuracy and add loss/optimization/generalization. |
| L06 | AI Scams and Phishing: How to Spot Them and Stay Safe | Keep/library | Consumer safety. |
| L07 | How AI Makes Pictures From Words: Image Generators Explained | Deepen/reframe | Can become a technical image-generation pipeline video if audience demand justifies it. |
| L08 | Smart Ways to Use AI Every Day (and How to Ask Better) | Keep/library | Consumer productivity. |

## 4. Custom script library (20 AI concept scripts)

These files are useful raw material but are short dialogue scripts, not finished technical packages. The notes inside some files already flag overlap with numbered episodes.

| File / topic | Initial disposition | Next treatment |
|---|---|---|
| ai-concepts-01-tokens | Deepen | Use with tokenization visual script; explain vocabulary/token IDs and tokenizer-specific behaviour. |
| ai-concepts-02-context-window | Combine/rewrite | Distinguish model context capacity from product memory and conversation storage. |
| ai-concepts-03-llm | Combine/rewrite | Merge foundational material into L01/LLM architecture sequence; avoid duplicate definition video. |
| ai-concepts-04-inference | Deepen | Explain prefill, decoding, token generation and serving path at suitable depth. |
| ai-concepts-05-embeddings | Deepen | Add vector dimensions, similarity limitations, model choice and retrieval implications. |
| ai-concepts-06-system-prompt | Deepen | Explain instruction hierarchy, application assembly and prompt-injection boundaries. |
| ai-concepts-07-api | Deepen | Request/response lifecycle, authentication, streaming, errors, rate limits and versioning. |
| ai-concepts-08-rag | Combine/rewrite | Use the existing RAG pilot script as the architecture explainer; do not publish two shallow RAG intros. |
| ai-concepts-09-fine-tuning | Deepen | Compare fine-tuning, prompting and retrieval; explain dataset and evaluation implications. |
| ai-concepts-10-guardrails | Deepen | Map controls across input, orchestration, tool execution and output; explain limitations. |
| ai-concepts-11-vector-database | Deepen | Cover indexing, approximate nearest-neighbour search, metadata filtering and operational trade-offs. |
| ai-concepts-12-chunking | Deepen | Explain chunk boundaries, overlap, semantic structure and retrieval evaluation. |
| ai-concepts-13-hallucination | Combine/retire duplicate | Duplicate of ep003/L02; redirect to evaluation and grounded-generation content. |
| ai-concepts-14-temperature | Combine/rewrite | Place under decoding/sampling with top-p and deterministic settings; distinguish model/API behaviour. |
| ai-concepts-15-latency | Deepen | Explain time-to-first-token, inter-token latency, network, queueing and serving bottlenecks. |
| ai-concepts-16-model-routing | Deepen | Routing architecture, policies, fallback, cost/latency/quality evaluation. |
| ai-concepts-17-tool-calling | Deepen | Model tool request vs application execution, schemas, validation, authorization and retries. |
| ai-concepts-18-evaluation | Deepen | Offline/online evaluation, datasets, rubrics, regression tests and production monitoring. |
| ai-concepts-19-mcp | Deepen | Protocol architecture, host/client/server roles, capabilities, auth and trust boundaries. |
| ai-concepts-20-ai-agents | Deepen | Agent control loop, state, planning, tool use, stop conditions and human approval. |

Other scripts inspected: `what-is-rag.txt`, `what-is-a-prompt.txt`, `what-is-an-slm.txt`, `llm-vs-slm.txt`, `ollama.txt`, and the dedicated tokenization visual script. These should be treated as additional topic drafts, not as part of the 20-file numbered concept sequence.

## 5. Recommended learning sequence

This is the proposed new technical curriculum, not a decision to publish every item as a separate Short. Each module can have a Short for one learning outcome and a detailed video when the explanation needs depth.

| Order | Module | Core learning outcome | Existing material to reuse |
|---|---|---|---|
| 1 | From text to tokens | Explain tokenizer output, subword units, IDs and sequence order | ai-concepts-01, tokenization visual script, L01 |
| 2 | Embeddings and vector space | Explain vector representations, similarity and limits | ai-concepts-05 |
| 3 | Inside an LLM | Explain transformer-level building blocks at a high level, without claiming a human-like thought process | ep004, L01, ai-concepts-03 |
| 4 | Inference and decoding | Explain how serving turns input into generated tokens; introduce sampling | ai-concepts-04, ai-concepts-14 |
| 5 | Context windows and context assembly | Explain what is supplied to the model for one inference request | ai-concepts-02, ep019/026 after reconciliation |
| 6 | RAG architecture | Explain offline ingestion/indexing and online retrieval/generation, including the join at context assembly | what-is-rag.txt, ai-concepts-08, ep028 |
| 7 | Retrieval quality | Explain chunking, vector indexing, filtering, reranking and evaluation | ai-concepts-11/12 |
| 8 | Building an AI application | Explain API request lifecycle, prompt assembly, streaming, errors and controls | ai-concepts-06/07 |
| 9 | Tool calling | Explain model-requested tool call vs application execution and returned result | ai-concepts-17 |
| 10 | MCP integration | Explain host/client/server and capability boundaries | ai-concepts-19 |
| 11 | Agent orchestration | Explain stateful multi-step control loops, stopping and permissions | ep029, ai-concepts-20 |
| 12 | Evaluation and observability | Explain how to test quality before and after deployment | ai-concepts-18 |
| 13 | Production AI systems | Explain routing, latency, cost, fallbacks and monitoring | ai-concepts-15/16 |
| 14 | Enterprise AI security | Explain identity, authorization, data boundaries, prompt injection and tool risk | ai-concepts-10 plus new research |

**Pilot selection:** RAG remains the first visual-engine acceptance pilot because it naturally tests persistent objects and two connected lanes. It is not necessarily the first episode in the final curriculum. Tokenization is the second visual-engine test because it tests progressive transformation and sequence order.

## 6. RAG pilot: editorial assessment and storyboard brief

### Existing script strengths
- Correctly introduces RAG as retrieving external knowledge and supplying it to an LLM at answer time.
- Includes document extraction, chunking, embeddings, vector indexing, query embedding, similarity retrieval, top-K selection, optional reranking, context assembly and answer generation.
- Notes that RAG does not guarantee correctness and that poor retrieval or misleading sources can still cause incorrect answers.

### Gaps to close before rendering
- Add claim/source mapping and verify terminology against primary documentation.
- Clarify that the ingestion/indexing lane is typically a preparation path, not repeated from scratch for every user question.
- Clarify that the query is embedded in a compatible vector space with the indexed document chunks (normally using the same embedding model/version or a compatible configured space).
- Show metadata filtering as an optional retrieval constraint, not an obligatory stage in every system.
- Show reranking as optional and distinguish candidate retrieval from final context selection.
- Show the application/orchestrator boundary: the model does not independently open the vector database; the application executes retrieval and assembles context.
- Make the answer-generation boundary explicit: the LLM receives the user's question plus selected context; source citations are application/data dependent, not guaranteed by RAG itself.
- Explain that retrieval grounding can reduce reliance on parametric knowledge but does not guarantee factuality, source quality or citation correctness.

### Visual storyboard acceptance brief

**Canvas:** existing AInation portrait format and studio identity. Dad–Teen remain in the established environment. The technical board is the explanatory stage; do not replace the channel with a plain whiteboard video.

**Persistent objects:** source documents, parser/extractor, chunk set, embedding model, vector index, user/query, query embedding, retriever, optional filter/reranker, selected context, prompt assembly/application boundary, LLM and answer with optional source references.

**Lane A — offline preparation/indexing:**
1. Documents enter the ingestion boundary.
2. Extracted text becomes visibly segmented into chunks.
3. Each chunk flows through the embedding model.
4. Vectors plus metadata enter a persistent vector index.
5. The completed index remains on screen while the online lane begins.

**Lane B — online question/answer:**
1. User question enters the application.
2. Query is embedded.
3. Retriever searches the existing index; candidate chunks visibly return.
4. Optional metadata filter/reranker narrows candidates (label optional).
5. Selected passages join the question at context assembly.
6. Application sends the assembled prompt/context to the LLM.
7. LLM generates an answer; source references are shown only as an optional application output.

**Join point:** online retrieval reads from the offline-built index. The two lanes must visibly connect at the index/retrieval boundary and later at context assembly. Do not depict a single left-to-right chain that hides the separation.

**Animation rules:**
- Stable node positions and connector endpoints; no layout reflow after reveal.
- Previously introduced objects persist when later dialogue refers to them.
- Draw/reveal nodes and connectors in narration order; animate data packets along existing connectors.
- Use distinct visual language for documents/text, vectors/index, query and generated response.
- Avoid a carousel of disconnected cards, generic icons, or random decorative motion.
- Use concise labels legible at phone size; no tiny paragraph text in diagram nodes.
- No invented vector values, similarity scores, top-K counts or benchmark claims.

**Render acceptance:** render-only; inspect full portrait MP4 and representative frames for lane separation, topology, connector endpoints, object persistence, narration sync, caption overlap, legibility, pacing and accuracy. CI passing is necessary but not sufficient. No upload or publishing.

## 7. Research checklist for the RAG package

Before final script approval, collect primary references for:
- RAG's retrieval + generation pattern and distinction from model training.
- Embeddings and vector similarity/search.
- Chunking and retrieval quality trade-offs.
- Vector database metadata filtering and optional reranking.
- Application orchestration/context assembly and model request.
- Grounding/citation limitations and failure modes.

Record source URL, title, publisher, version/date and the exact claims supported. Do not claim every RAG system uses the same database, similarity metric, chunking strategy, reranker or citation behaviour.

## 8. What this audit did not do

- Did not alter or delete existing episode/script content.
- Did not change episode queue/state, upload settings, OAuth, secrets, workflows or schedules.
- Did not verify every factual claim in all 48 Shorts and 8 long-form episodes.
- Did not review finished MP4s for all catalogue items.
- Did not render the RAG pilot or tokenization pilot.
- Did not approve PR #35 for merge.

## 9. Next implementation gates

1. Owner reviews this inventory and confirms the first learning sequence.
2. Fact-check and source-map the RAG script.
3. Create the explicit RAG storyboard data file using stable object IDs and lane/connector contracts.
4. Add schema validation and topology tests before adding renderer features.
5. Render-only pilot and inspect the actual MP4.
6. Fix observed issues, then repeat with tokenization.
7. Only after both visual proofs are accepted should the integrated visual-engine PR be considered for merge.


## 10. Initial RAG source register (research checked 2026-12-09)

These sources support the pilot's general architecture and limitations. The final script should map each factual claim to one or more of these sources and should distinguish general patterns from product-specific implementations.

| Claim area | Source | What it supports / caution |
|---|---|---|
| Foundational RAG concept | Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020: https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html | Foundational research describes combining parametric generation with non-parametric retrieved knowledge, including a dense vector index and neural retriever. The original paper's model formulation is not identical to every modern production RAG application. |
| General application flow | Microsoft Learn, *Retrieval augmented generation (RAG) and indexes*: https://learn.microsoft.com/en-us/azure/foundry/concepts/retrieval-augmented-generation | Supports retrieve → augment → generate, the role of an index, embeddings and application-provided grounding context. It is a Microsoft product guide; avoid implying all RAG systems use Azure components. |
| Ingestion and indexing | UK Government, *AI Insights: RAG Systems*: https://www.gov.uk/government/publications/ai-insights/ai-insights-rag-systems-html | Supports ingestion/preprocessing, chunking, embeddings and storing chunks/embeddings in an index. Details vary by source modality and implementation. |
| Retrieval and reranking | Microsoft Azure Architecture Center, *RAG information retrieval phase*: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-information-retrieval | Supports broad candidate retrieval followed by optional result merging/reranking/truncation; highlights precision/recall and latency trade-offs. Do not make reranking look mandatory. |
| Failure modes and security | Microsoft Learn RAG guide above | Supports limitations: poor preparation/retrieval/prompt design can cause inaccurate answers; grounding does not eliminate hallucinations; uncontrolled access can expose sensitive indexed content; retrieval/reranking add latency and retrieved text consumes token budget. |

### Claim-to-source reminders for the script

- “RAG retrieves external information and supplies it to an LLM at answer time”: Lewis et al.; Microsoft Learn.
- “Documents may be preprocessed, chunked, embedded and indexed”: GOV.UK; Microsoft Learn.
- “At question time, the application retrieves relevant passages and combines them with the question before model generation”: Microsoft Learn.
- “Reranking may be used to improve ordering/precision, but adds processing and latency”: Microsoft Azure Architecture Center.
- “RAG can improve grounding but cannot guarantee correctness; data preparation, retrieval quality and access controls matter”: Microsoft Learn.

The source register is a research starting point, not a substitute for checking the exact wording in the linked documents during final script approval.
