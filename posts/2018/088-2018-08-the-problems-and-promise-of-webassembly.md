# 088 · The Problems and Promise of WebAssembly

🇧🇷 [Leia em português](088-2018-08-the-problems-and-promise-of-webassembly.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-08-16 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~11 min (2610 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `webassembly`, `wasm` |
| **CVEs** | [CVE-2018-4121](https://www.cve.org/CVERecord?id=CVE-2018-4121), [CVE-2018-4222](https://www.cve.org/CVERecord?id=CVE-2018-4222), [CVE-2018-5093](https://www.cve.org/CVERecord?id=CVE-2018-5093), [CVE-2018-6092](https://www.cve.org/CVERecord?id=CVE-2018-6092) |
| **Original post** | https://projectzero.google/2018/08/the-problems-and-promise-of-webassembly.html |

## Summary

Overview of WebAssembly (modules, instances, execution) and its attack surface, with three vulnerabilities found in browser implementations.

## Study checklist

- [ ] WebAssembly format and pipeline
- [ ] Attack surface in JS engines
- [ ] Implementation bugs

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>

<details><summary>Sections of the original post</summary>

- Building WebAssembly
- WebAssembly Modules
- WebAssembly Instances
- Execution
- The Future

</details>

## External references cited

**Paper / PDF**

- [Apple safari wasm section vuln write up 2018 04 16](https://labs.mwrinfosecurity.com/assets/BlogFiles/apple-safari-wasm-section-vuln-write-up-2018-04-16.pdf)

**Blog post / write-up**

- [High level goals](http://webassembly.org/docs/high-level-goals/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.md) · [Next post →](../../posts/2018/089-2018-09-oatmeal-on-universal-cereal-bus.md)
