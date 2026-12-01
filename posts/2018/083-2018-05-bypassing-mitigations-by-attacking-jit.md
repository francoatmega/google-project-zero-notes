# 083 · Bypassing Mitigations by Attacking JIT Server in Microsoft Edge

🇧🇷 [Leia em português](083-2018-05-bypassing-mitigations-by-attacking-jit.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-05-10 |
| **Author** | Ivan Fratric |
| **Reading time** | ~1 min (244 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [JavaScript engine / JIT](../../TOPICS.md#components-js-engine) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `edge`, `acg`, `out-of-process-jit` |
| **Original post** | https://projectzero.google/2018/05/bypassing-mitigations-by-attacking-jit.html |

## Summary

With ACG, Edge moved the JIT to another process; Ivan Fratric shows how to attack that JIT server to bypass the mitigation (short post + whitepaper).

## Study checklist

- [ ] Arbitrary Code Guard (ACG)
- [ ] Out-of-process JIT
- [ ] Mitigation bypass

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

## External references cited

**Paper / PDF**

- [JIT Server whitepaper](https://github.com/google/p0tools/blob/master/JITServer/JIT-Server-whitepaper.pdf)

**Blog post / write-up**

- [Arbitrary Code Guard (ACG)](https://blogs.windows.com/msedgedev/2017/02/23/mitigating-arbitrary-native-code-execution/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/082-2018-04-windows-exploitation-tricks-exploiting.md) · [Next post →](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.md)
