# 157 · JITSploitation I: A JIT Bug

🇧🇷 [Leia em português](157-2020-09-jitsploitation-one.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-09-01 |
| **Author** | Samuel Groß |
| **Reading time** | ~14 min (3307 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [JIT compiler bug](../../TOPICS.md#bug_classes-jit-bug), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw) |
| **Keywords** | `javascriptcore`, `cse`, `dfg`, `addrof`, `fakeobj`, `jitsploitation` |
| **CVEs** | [CVE-2020-9802](https://www.cve.org/CVERecord?id=CVE-2020-9802), [CVE-2020-9870](https://www.cve.org/CVERecord?id=CVE-2020-9870), [CVE-2020-9910](https://www.cve.org/CVERecord?id=CVE-2020-9910) |
| **Series** | [JITSploitation](../../README.md#series-jitsploitation) — part 1 of 3 · [next part](../../posts/2020/159-2020-09-jitsploitation-two.md) → |
| **Original post** | https://projectzero.google/2020/09/jitsploitation-one.html |

## Summary

Samuel Groß's series: CVE-2020-9802, a CSE bug in JavaScriptCore's JIT leading to out-of-bounds access, addrof and fakeobj.

## Study checklist

- [ ] Common-Subexpression Elimination
- [ ] JIT bugs
- [ ] addrof/fakeobj

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. <sub>CTF / wargame · advanced</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 158 JITSploitation III: Subverting Control Flow](../../posts/2020/158-2020-09-jitsploitation-three.md "JITSploitation III: Subverting Control Flow")
- [🔴 159 JITSploitation II: Getting Read/Write](../../posts/2020/159-2020-09-jitsploitation-two.md "JITSploitation II: Getting Read/Write")

<details><summary>Sections of the original post</summary>

- Introduction
- Common-Subexpression Elimination (CSE)
- The Bug
- Achieving Out-Of-Bounds
- Addrof/Fakeobj
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)

**Blog post / write-up**

- [An introduction to speculative optimization in v8](https://ponyfoo.com/articles/an-introduction-to-speculative-optimization-in-v8)
- [Speculation in javascriptcore](https://webkit.org/blog/10308/speculation-in-javascriptcore/)
- [Revisiting javascriptcore internals boxed vs unboxed browser 0x06](https://liveoverflow.com/revisiting-javascriptcore-internals-boxed-vs-unboxed-browser-0x06/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/156-2020-08-mms-exploit-part-5-defeating-aslr-getting-rce.md) · [Next post →](../../posts/2020/158-2020-09-jitsploitation-three.md)
