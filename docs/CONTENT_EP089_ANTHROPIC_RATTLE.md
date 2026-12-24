# EP089 research notes — Anthropic Rattle

**Created:** 2026-12-24T11:00:00+05:30  
**Editorial status:** Scripted for native episode validation and isolated preview; not a claim that Rattle is production-ready.

## Core explanation

Rattle is a Rust-like, dependently typed programming language published by Anthropic as a research preview on 2026-12-17. Its goal is to make program correctness claims checkable through compilation to x86-64 Linux executable code.

- Functions can declare `requires` preconditions and `ensures` postconditions. These clauses are propositions written in AnTT; they are not runtime checks.
- The compiler turns contracts into proof obligations. AnTT is the proof assistant that checks those proofs.
- Rattle's formal program semantics are defined on MIR, its intermediate representation. Verified backends prove that lowering preserves the program's meaning down to the executable.
- Important boundary: the source-language front end that lowers Rattle source to MIR is trusted, not proved correct. The toolchain also has a trusted base and assumptions about the x86/Linux model.
- Anthropic's repository demonstrates a verified zlib decompressor and a verified ray tracer. These are project demonstrations, not a blanket guarantee for arbitrary programs.
- The project is a research preview, is not maintained or accepting contributions, is not security audited, supports x86-64 Linux only, and has known limitations. Anthropic explicitly says not to use Rattle or AnTT for production.

## Script guardrails

1. Do not say Rattle is a new AI model, a Rust replacement, or production-ready.
2. Do not say tests are obsolete. Tests and proofs answer different questions; proofs only establish properties captured by the specification and within the trusted assumptions.
3. Do not imply every compiler stage is proved: the source-to-MIR front end remains trusted.
4. Do not present Anthropic's performance targets as independently verified benchmarks.
5. The AI angle is the research direction: models may help author code and proofs, while a proof checker checks the proof. Human responsibility for the specification remains.

## Primary sources

- Anthropic Rattle repository and project overview: https://github.com/anthropics/rattle
- Rattle guide (contracts, proof obligations, language limitations): https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md
- Rattle README (compiler architecture, demos, platform and security limitations): https://github.com/anthropics/rattle/blob/main/rattle/README.md
- AnTT README (proof assistant): https://github.com/anthropics/rattle/blob/main/antt/README.md

## Release-date corroboration

- The Next Web, 2026-12-20, reports that Anthropic posted Rattle to GitHub on December 17, 2026: https://thenextweb.com/news/anthropic-rattle-programming-language-formal-verification
- The repository's official README is the primary source for technical and safety claims; use the news report only for the publication date context.
