# 257 · Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines

🇧🇷 [Leia em português](257-2026-10-fuzzing-v-AI.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-10-27 |
| **Author** | Samuel Groß |
| **Reading time** | ~28 min (6529 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [AI-assisted research](../../TOPICS.md#techniques-ai-assisted) |
| **Keywords** | `fuzzilli`, `big-sleep`, `v8`, `llm` |
| **Series** | [Project Naptime / Big Sleep (AI)](../../README.md#series-naptime-big-sleep) — part 3 of 3 · ← [previous part](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md) |
| **Original post** | https://projectzero.google/2026/10/fuzzing-v-AI.html |

## Summary

Comparison on V8: Big Sleep found more bugs than Fuzzilli (45 vs. 37) with 25% overlap; analysis of memorisation, difficulty and components.

## Study checklist

- [ ] Complementary tools
- [ ] Comparison methodology

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Coverage-guided JavaScript engine fuzzer based on an intermediate language (FuzzIL).

## Read first

- [🟡 225 From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md "From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code")

<details><summary>Sections of the original post</summary>

- Summary
- Introduction
- Part 1: Production Statistics
- Part 2: Overlap
- Bugtracker Overlap
- Overlap Experiment
- Memorization
- Difficulty
- Components
- Prompting
- Summary
- Part 3: Shape of Bugs
- BigSleep: Chrome Bug 449760249 (October 2025)
- Background: TDZ and Hole Check Elision
- The Original Vulnerability
- Discovery of the Variant
- Proof of Concept
- BigSleep: Chrome Bug 443765373 (September 2025)
- Background: Exception handling in V8
- The Bug
- Fuzzilli: Chrome Bug 40076141 (November 2023)
- Background: Value Representation in V8
- The Testcase
- The Graph Builder
- The MaglevPhiRepresentationSelector

</details>

## External references cited

**Blog post / write-up**

- [Chrome stronger with every update](https://blog.google/security/chrome-stronger-with-every-update/)
- [Gemini 3 6 flash](https://deepmind.google/models/model-cards/gemini-3-6-flash)
- [Pointer compression](https://v8.dev/blog/pointer-compression)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/256-2026-10-emergency-patching.md) · [Next post →](../../posts/2026/258-2026-11-disclosure-policy.md)
