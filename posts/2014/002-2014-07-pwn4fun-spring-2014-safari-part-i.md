# 002 · pwn4fun Spring 2014 - Safari - Part I

🇧🇷 [Leia em português](002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-07-24 |
| **Author** | Ian Beer |
| **Reading time** | ~18 min (4148 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [JavaScript engine / JIT](../../TOPICS.md#components-js-engine) |
| **Bug classes** | [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [ROP / JOP](../../TOPICS.md#techniques-rop), [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `safari`, `javascriptcore`, `webkit`, `pwn4fun`, `lp64` |
| **Series** | [pwn4fun Safari](../../README.md#series-pwn4fun-safari) — part 1 of 2 · [next part](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.md) → |
| **Original post** | https://projectzero.google/2014/07/pwn4fun-spring-2014-safari-part-i_24.html |

## Summary

Ian Beer describes the pwn4fun (CanSecWest 2014) exploit against Safari: an integer truncation bug in JavaScriptCore turned into unbounded copies, address leaks, allocation/free primitives and code execution via ROP inside the sandboxed renderer.

## Study checklist

- [ ] Variant analysis: finding new bugs from old patches
- [ ] Integer truncation on LP64 and unbounded copies
- [ ] Heap feng shui in WebKit/JSC
- [ ] Info leaks: WebCore base and JS string addresses
- [ ] Building a ROP payload in the renderer

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 010 pwn4fun Spring 2014 - Safari - Part II](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.md "pwn4fun Spring 2014 - Safari - Part II")
- [🟡 018 Taming the wild copy: Parallel Thread Corruption](../../posts/2015/018-2015-03-taming-wild-copy-parallel-thread.md "Taming the wild copy: Parallel Thread Corruption")
- [🟡 024 What is a "good" memory corruption vulnerability?](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md "What is a 'good' memory corruption vulnerability?")
- [🟢 025 When ‘int’ is the new ‘short’](../../posts/2015/025-2015-07-when-int-is-new-short.md "When ‘int’ is the new ‘short’")

<details><summary>Sections of the original post</summary>

- LP64
- Exploiting unbounded copies
- The heap
- Leaking useful addresses
- Allocation and free primitives
- Leaking useful things
- WebCore base address leak
- Arbitrary javascript string address leak
- Code execution
- ROP payload

</details>

## External references cited

**Talk / slides / video**

- [immunityinc.com/infiltrate/archives/webkit_heap.pdf](https://immunityinc.com/infiltrate/archives/webkit_heap.pdf)
- [BH US 12 Serna Leak Era Slides](https://media.blackhat.com/bh-us-12/Briefings/Serna/BH_US_12_Serna_Leak_Era_Slides.pdf)

**Blog post / write-up**

- [Pwning lulzand charity](http://www.pwn2own.com/2014/03/pwning-lulzand-charity/)
- [Heap feng shui](http://www.phreedom.org/research/heap-feng-shui/heap-feng-shui.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/001-2014-07-announcing-project-zero.md) · [Next post →](../../posts/2014/003-2014-07-mac-os-x-and-iphone-sandbox-escapes.md)
