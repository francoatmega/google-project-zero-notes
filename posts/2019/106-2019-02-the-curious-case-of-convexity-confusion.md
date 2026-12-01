# 106 · The Curious Case of Convexity Confusion

🇧🇷 [Leia em português](106-2019-02-the-curious-case-of-convexity-confusion.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-02-05 |
| **Author** | Ivan Fratric |
| **Reading time** | ~21 min (4835 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis), [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `skia`, `convexity`, `path-rasterisation` |
| **Original post** | https://projectzero.google/2019/02/the-curious-case-of-convexity-confusion.html |

## Summary

Analysis of an external Skia bug related to classifying convex paths, exploring how precision/convexity issues lead to out-of-bounds writes, plus variants.

## Study checklist

- [ ] Path rasterisation in Skia
- [ ] Convexity and security assumptions
- [ ] Variant analysis

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>

## Read first

- [🟡 085 Drawing Outside the Box: Precision Issues in Graphic Libraries](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.md "Drawing Outside the Box: Precision Issues in Graphic Libraries")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md) · [Next post →](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.md)
