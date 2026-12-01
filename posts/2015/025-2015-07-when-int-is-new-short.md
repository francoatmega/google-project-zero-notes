# 025 · When ‘int’ is the new ‘short’

🇧🇷 [Leia em português](025-2015-07-when-int-is-new-short.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-07-07 |
| **Author** | Mark Brand |
| **Reading time** | ~4 min (1022 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `chrome`, `iobuffer`, `integer-truncation`, `api-design` |
| **Original post** | https://projectzero.google/2015/07/when-int-is-new-short.html |

## Summary

A Chrome bug caused by the design of the IOBuffer API, which uses int for sizes: integer truncation on large buffers leads to an overflow.

## Study checklist

- [ ] Integer truncation (size_t to int)
- [ ] API design as a source of bugs
- [ ] Chrome network stack

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read first

- [🔴 002 pwn4fun Spring 2014 - Safari - Part I](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md "pwn4fun Spring 2014 - Safari - Part I")

## Read next (later posts that cite this one)

- [🔴 056 Return to libstagefright: exploiting libutils on Android](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.md "Return to libstagefright: exploiting libutils on Android")

## External references cited

**Blog post / write-up**

- [Chrome sandbox part 1 of 3 overview](http://blog.azimuthsecurity.com/2010/05/chrome-sandbox-part-1-of-3-overview.html)
- [Tale of two pwnies part 1](http://blog.chromium.org/2012/05/tale-of-two-pwnies-part-1.html)
- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md) · [Next post →](../../posts/2015/026-2015-07-from-inter-to-intra-gaining-reliability.md)
