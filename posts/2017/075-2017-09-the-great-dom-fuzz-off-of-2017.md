# 075 · The Great DOM Fuzz-off of 2017

🇧🇷 [Leia em português](075-2017-09-the-great-dom-fuzz-off-of-2017.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-09-21 |
| **Author** | Ivan Fratric |
| **Reading time** | ~9 min (2166 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `domato`, `dom`, `grammar-fuzzing`, `coverage` |
| **CVEs** | [CVE-2016-9079](https://www.cve.org/CVERecord?id=CVE-2016-9079) |
| **Original post** | https://projectzero.google/2017/09/the-great-dom-fuzz-off-of-2017.html |

## Summary

Ivan Fratric fuzzes the DOM engines of the major browsers with Domato (grammar-based) and compares results; also tests coverage-guided fuzzing.

## Study checklist

- [ ] Grammar-based fuzzing (Domato)
- [ ] DOM bugs (UAF)
- [ ] Comparing browsers
- [ ] Coverage-guided vs. generative

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/domato](https://github.com/googleprojectzero/domato) — Grammar-based DOM fuzzer, also used for VBScript and other languages.

## Read next (later posts that cite this one)

- [🟡 085 Drawing Outside the Box: Precision Issues in Graphic Libraries](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.md "Drawing Outside the Box: Precision Issues in Graphic Libraries")
- [🔴 091 365 Days Later: Finding and Exploiting Safari Bugs using Publicly Available Tools](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.md "365 Days Later: Finding and Exploiting Safari Bugs using Publicly Available Tools")

<details><summary>Sections of the original post</summary>

- Introduction
- The fuzzer
- Setup
- Results
- Experimenting with coverage-guided DOM fuzzing
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.md) · [Next post →](../../posts/2017/076-2017-09-over-air-vol-2-pt-1-exploiting-wi-fi.md)
