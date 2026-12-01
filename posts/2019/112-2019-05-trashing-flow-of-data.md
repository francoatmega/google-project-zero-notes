# 112 · Trashing the Flow of Data

🇧🇷 [Leia em português](112-2019-05-trashing-flow-of-data.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-05-10 |
| **Author** | Stephen Röttger |
| **Reading time** | ~10 min (2319 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [JIT compiler bug](../../TOPICS.md#bug_classes-jit-bug), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `v8`, `turbofan`, `fuzzilli`, `addrof`, `fakeobj` |
| **Original post** | https://projectzero.google/2019/05/trashing-flow-of-data.html |

## Summary

A bug in V8's TurboFan compiler (crbug 944062) found by fuzzing (Fuzzilli) and audit; explains the flow analysis error and how to get a leak and arbitrary write.

## Study checklist

- [ ] JIT compilers and optimisations
- [ ] Typing/analysis bugs in TurboFan
- [ ] addrof/fakeobj and arbitrary write

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. <sub>CTF / wargame · advanced</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Coverage-guided JavaScript engine fuzzer based on an intermediate language (FuzzIL).

## Read next (later posts that cite this one)

- [🔴 138 Escaping the Chrome Sandbox with RIDL](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.md "Escaping the Chrome Sandbox with RIDL")

<details><summary>Sections of the original post</summary>

- The Vulnerability
- Information Leak
- Arbitrary Write
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [v8.dev/blog/trash-talk](https://v8.dev/blog/trash-talk)

**Blog post / write-up**

- [Elements kinds](https://v8.dev/blog/elements-kinds)
- [Exploiting math expm1 v8](https://abiondo.me/2019/01/02/exploiting-math-expm1-v8/#javascript-exploitation-primitives)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.md) · [Next post →](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.md)
