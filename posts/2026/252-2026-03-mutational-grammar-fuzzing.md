# 252 · On the Effectiveness of Mutational Grammar Fuzzing

🇧🇷 [Leia em português](252-2026-03-mutational-grammar-fuzzing.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-03-05 |
| **Author** | Ivan Fratric |
| **Reading time** | ~8 min (1943 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `grammar-fuzzing`, `coverage`, `corpus-diversity` |
| **Original post** | https://projectzero.google/2026/03/mutational-grammar-fuzzing.html |

## Summary

More coverage does not mean more bugs, and grammar fuzzing tends to produce large, similar samples; proposes a simple solution.

## Study checklist

- [ ] Coverage-guided grammar fuzzing
- [ ] Corpus problems
- [ ] Practical improvements

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Binary, coverage-guided fuzzer for Windows, macOS, Linux and Android (closed-source targets).

## Read first

- [🟡 184 Fuzzing Closed-Source JavaScript Engines with Coverage Feedback](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.md "Fuzzing Closed-Source JavaScript Engines with Coverage Feedback")

<details><summary>Sections of the original post</summary>

- Issue #1: More coverage does not mean more bugs
- Issue #2: Mutational grammar fuzzing tends to produce samples that are very similar
- A simple solution?
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [XSLT implementations in web browsers](https://www.youtube.com/watch?v=U1kc7fcF5Ao)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/251-2026-02-gphfh-deep-dive.md) · [Next post →](../../posts/2026/253-2026-05-pixel-10-exploit.md)
