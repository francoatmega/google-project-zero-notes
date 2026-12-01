# 085 · Drawing Outside the Box: Precision Issues in Graphic Libraries

🇧🇷 [Leia em português](085-2018-07-drawing-outside-box-precision-issues-in.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-07-26 |
| **Author** | Mark Brand and Ivan Fratric |
| **Reading time** | ~22 min (5160 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review), [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `skia`, `swiftshader`, `floating-point`, `rasterisation`, `bug-class` |
| **Original post** | https://projectzero.google/2018/07/drawing-outside-box-precision-issues-in.html |

## Summary

A rare bug class: limited-precision (float) arithmetic invalidating security assumptions in SwiftShader and Skia, leading to out-of-bounds writes.

## Study checklist

- [ ] Floating-point precision errors
- [ ] Rasterisation and clipping
- [ ] SwiftShader and Skia in Chrome

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>

## Read first

- [🟡 075 The Great DOM Fuzz-off of 2017](../../posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.md "The Great DOM Fuzz-off of 2017")

## Read next (later posts that cite this one)

- [🔴 094 Heap Feng Shader: Exploiting SwiftShader in Chrome](../../posts/2018/094-2018-10-heap-feng-shader-exploiting-swiftshader.md "Heap Feng Shader: Exploiting SwiftShader in Chrome")
- [🟡 106 The Curious Case of Convexity Confusion](../../posts/2019/106-2019-02-the-curious-case-of-convexity-confusion.md "The Curious Case of Convexity Confusion")

<details><summary>Sections of the original post</summary>

- SwiftShader
- Skia
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Universal rendering with swiftshader](https://blog.chromium.org/2016/06/universal-rendering-with-swiftshader.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.md) · [Next post →](../../posts/2018/086-2018-08-adventures-in-vulnerability-reporting.md)
