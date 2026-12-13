# AInation Studio — 40-episode technical content batch

**Created:** 2026-12-13 11:30 IST  
**Branch:** `content/aination-40-technical-episodes`  
**Scope:** AInation Studio only  
**Status:** 40 draft custom scripts committed; static checks and render review pending. No upload or publishing workflow was run.

## Editorial objective

Build approximately 40 days of publishing buffer while moving AInation from broad, introductory AI explainers toward professional, technically useful AI engineering education. Keep the Dad–Teen format and English narration, but explain mechanisms, architecture, implementation choices, limitations, security and operational trade-offs.

The batch uses the existing `scripts/*.txt` custom-script format. It does not create `episodes/<id>/episode.json` entries or modify production state.

## Trend evidence used (snapshot: 13 December 2026)

Different sources measure different things. These are discovery signals, not a claim that one topic is the universal most-searched YouTube query.

| Signal | Reported evidence | Editorial implication |
|---|---|---|
| AI agents | 20.8% of the sources in one 6–12 Dec discussion sample mentioned AI agents; MCP was 5.8%. | Lead with agents and MCP. |
| MCP / RAG / multimodal | AI FYD's 13 Dec radar ranked MCP 81 (+125%), RAG 72 (+50%) and multimodal +10% among its tracked signals. | Give MCP and retrieval engineering substantial coverage. |
| Developer adoption | Stack Overflow's 2026 survey reports coding assistants/agents as a leading AI use case (66%). | Include coding-agent architecture and evaluation. |
| WebMCP / agent sandbox | Plushcap's November 2026 tracked mentions showed WebMCP +378.6% and agent sandbox +358.3%. | Include emerging WebMCP and sandboxing, while treating mention growth as attention—not proof of adoption. |
| World models / robotics | A 13-week research trend summary reported world models +41% and robotics/embodied AI +35% in paper-share growth. | Include one forward-looking world-model episode. |

## Episode sequence

The 40 scripts are stored as `scripts/tech-01-*.txt` through `scripts/tech-40-*.txt`.

| # | Topic | Main visual explanation |
|---:|---|---|
| 01 | MCP architecture: Host, Client and Server | Layered host/client/server architecture; animate a request and response across the boundary. |
| 02 | MCP Tools vs Resources vs Prompts | Three distinct capability lanes: action call, readable resource, reusable prompt template. |
| 03 | MCP JSON-RPC lifecycle | Sequence diagram: initialize, capability negotiation, list, call, result/error. |
| 04 | MCP transports: STDIO vs HTTP | Side-by-side local process pipes and remote HTTP message path. |
| 05 | MCP security and authorization | Identity → scoped permission → policy check → tool execution → audit trail. |
| 06 | MCP vs APIs vs function calling | Three-layer stack: model proposes call, protocol routes it, service API performs work. |
| 07 | WebMCP | Browser tab exposing registered tools; discover → invoke → execute in page context. Clearly label as an evolving draft/early preview. |
| 08 | A2A vs MCP | Split diagram: agent-to-agent task handoff versus agent-to-tool/data connection. |
| 09 | Agent loop | Continuous plan → act → observe → decide loop, with stop/error branches. |
| 10 | Agent architecture | Four layers: model, tool adapter, task state/memory, external policy gate. |
| 11 | Agent memory | Working, episodic and semantic memory stores; retrieval into current context. |
| 12 | Multi-agent patterns | Compare supervisor, handoff and parallel specialist topologies. |
| 13 | Workflow vs agent | Fixed deterministic pipeline beside adaptive agent loop; show where guardrails sit. |
| 14 | Browser agents | Observe page → locate control/DOM node → act → re-observe and verify. |
| 15 | Coding-agent harness | Model connected to repository, terminal, file tools, tests and sandbox; feedback loop from test results. |
| 16 | Agent evaluation | Task set → execution trace → outcome, tool-use, policy, latency and cost scorecards. |
| 17 | Agent observability | Nested trace/span timeline linking model calls, tools, retries and latency. |
| 18 | Agent sandboxing | Isolated execution boundary with filesystem, network, credential and resource limits. |
| 19 | Indirect prompt injection | Untrusted document enters context; show trust boundary and blocked unauthorized tool path. |
| 20 | Human approval and rollback | Draft action → preview → human approve/reject → execute; show rollback path. |
| 21 | Advanced RAG pipeline | Separate offline ingestion/indexing from online query/retrieval/rerank/context/generation. |
| 22 | Hybrid search | Parallel lexical/BM25 and vector retrieval lanes, then rank fusion. |
| 23 | RAG reranking | Candidate passages enter a query-aware reranker; reorder top results before context assembly. |
| 24 | GraphRAG | Entities and relationships form a graph; query traverses linked evidence with source references. |
| 25 | Agentic RAG | Search → inspect evidence → rewrite query or switch source → retrieve again → answer. |
| 26 | RAG evaluation | Retrieval recall/precision dashboard separated from answer faithfulness/citation checks. |
| 27 | Multimodal RAG | PDF page branches into text, OCR, table and image representations, all retaining source coordinates. |
| 28 | RAG chunking | Compare fixed windows, overlap, semantic boundaries and structure-aware document chunks. |
| 29 | Embeddings | Text mapped into vector space; show nearest-neighbour distance/similarity without implying truth. |
| 30 | Vector DB / HNSW | Layered navigable graph: coarse upper-level hops then detailed lower-level search. |
| 31 | Context engineering | Context assembly pipeline: instructions, user input, history, retrieval, tool results and state. |
| 32 | Long context vs RAG | Large context window versus selective retrieval; compare cost, coverage and evidence traceability. |
| 33 | Reasoning models | Test-time compute budget branches into candidate reasoning/verification before final answer. |
| 34 | Mixture of Experts | Token representation enters router; top-k experts activate; outputs are weighted and combined. |
| 35 | Inference serving | Concurrent requests → continuous batching → KV cache blocks → GPU execution. |
| 36 | Quantization | Weight precision comparison (FP16/INT8/4-bit) beside memory savings and quality trade-off. |
| 37 | Speculative decoding | Draft model proposes tokens; target model verifies a block; accepted tokens continue. |
| 38 | Open weights vs open source | Release transparency layers: weights, code, data, training recipe, evaluation and licence. |
| 39 | Real-time voice AI | Streaming audio → ASR/audio tokens → model → streaming TTS/audio; show turn-taking and latency. |
| 40 | World models | Observe environment → predict possible future states/actions → plan → act → compare with real sensors. |

## Script authoring rules

- Keep the existing `TITLE:`, `COVER:`, `HASHTAGS:`, `DESCRIPTION:`, `TAGS:`, `TITLE_BOARD:` and `DAD:/TEEN:` format.
- Target 110–180 spoken words, 9–16 dialogue lines, and roughly 45–90 seconds under the current script guide.
- Start with a concrete technical question or problem; avoid generic greetings and hype.
- Explain at least one mechanism, architecture component, trade-off or failure mode—not just a definition.
- Include a meaningful visual hint every 2–3 dialogue lines. Do not use generic tick/cross boards as the main explanation.
- Each episode needs a distinct visual metaphor/diagram from the table above. Labels should be short and readable on a phone.
- Ask for a topic suggestion before the final subscribe line, consistent with the existing channel convention.
- Verify time-sensitive product/version/support claims immediately before rendering. Prefer stable technical concepts in this batch.
- Never imply that MCP, WebMCP, A2A or agent protocols automatically provide security or interoperability without implementation-specific controls.
- For WebMCP, explicitly state that the December 2026 specification is a draft Community Group report, not a W3C Standard; browser support is early preview.
- For model/inference topics, explain trade-offs; do not claim quantization, MoE, speculative decoding or larger context is universally faster/better.

## Visual implementation dependency and acceptance gate

The scripts contain semantic picture hints, but the current `scripts/*.txt` parser does not itself guarantee the custom architecture animations in the table. Rich technical storyboards depend on the unified storyboard/visual-engine work in PR #35. Do not describe the new visual standard as delivered until the correct renderer actually renders it.

For each representative render:
1. Confirm the intended workflow, branch, commit and action are correct.
2. Use render-only/dry-run mode; never choose a publishing action for validation.
3. Inspect the actual MP4 at phone size, including every major scene transition.
4. Check diagram legibility, topology, connector routing, narration sync, captions, clipping and safe margins.
5. Reject generic icon-only substitutions where the storyboard calls for a real diagram or process animation.
6. Get owner approval before merging content/visual changes or enabling any publishing action.

## Research/source register

### Trend discovery
- Gradually AI trend snapshot (13 Dec 2026): https://www.gradually.ai/en/ai-trends/
- AI FYD Radar (updated 13 Dec 2026): https://aifyd.com/radar
- Stack Overflow Developer Survey 2026 — AI: https://survey.stackoverflow.co/2026/ai
- Plushcap DevTools Trends: https://www.plushcap.com/trends/monthly
- Half Badger weekly research trend summary: https://halfbadger.com/notes/2026-11-30

### Technical references
- MCP specification update (28 Jul 2026): https://blog.modelcontextprotocol.io/posts/2026-07-28/
- MCP SDK protocol overview: https://go.sdk.modelcontextprotocol.io/
- WebMCP draft Community Group report (10 Dec 2026): https://webmachinelearning.github.io/webmcp/
- Chrome for Developers — WebMCP: https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/webmcp
- Google Developers — A2A protocol: https://developers.googleblog.com/a2a-a-new-era-of-agent-interoperability/
- OpenAI — Practical guide to building agents: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
- OpenAI — Agents guide: https://developers.openai.com/api/docs/guides/agents
- OpenAI — Guardrails and human review: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
- OpenAI — Sandbox agents: https://developers.openai.com/api/docs/guides/agents/sandboxes
- OWASP GenAI Top 10 (2026): https://genai.owasp.org/top-10-for-llm-applications-2026/
- OWASP prompt injection glossary: https://genai.owasp.org/glossary/prompt-injection/
- Microsoft Learn — RAG retrieval and reranking: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-information-retrieval
- Microsoft Learn — retrieval quality: https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality
- vLLM documentation: https://docs.vllm.ai/en/latest/
- Hugging Face — Mixture of Experts: https://huggingface.co/docs/transformers/experts_interface
- World Economic Forum — world models and physical AI: https://www.weforum.org/stories/artificial-intelligence/world-models-help-ai-navigate-physical-world

## Current batch status

- [x] 40 custom-script files drafted in `scripts/`.
- [x] Topics selected using recent trend signals and the existing AInation library/state review.
- [x] Visual concept defined for all 40.
- [x] Static structure audit: all 40 files exist; 12–14 dialogue lines, 153–180 spoken words, 3–4 picture hints, titles ≤70 characters and dialogue lines ≤230 characters.\n- [ ] Run the repository's actual custom-script parser/validator against all 40 files.
- [ ] Review technical claims and source coverage per script.
- [ ] Run a representative render-only test for MCP, agent, RAG and inference topics.
- [ ] Inspect actual output frames and confirm the new technical visuals are genuinely present.
- [ ] Obtain owner approval before merge or publishing.


## 2026-12-13 — Parser compatibility follow-up
- [x] Updated all 40 `TITLE_BOARD` headers to use the parser's supported `->` delimiter, enabling the intended two-sided title board instead of silently falling back to the default title.
- [x] Rechecked all 40 titles, spoken-word counts, dialogue line counts, hint counts and opening-board delimiters.
- [ ] Actual Python parser execution and render-only MP4 review remain pending.
