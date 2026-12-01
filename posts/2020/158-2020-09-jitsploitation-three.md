# 158 · JITSploitation III: Subverting Control Flow

🇧🇷 [Leia em português](158-2020-09-jitsploitation-three.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-09-01 |
| **Author** | Samuel Groß |
| **Reading time** | ~19 min (4458 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [JIT compiler bug](../../TOPICS.md#bug_classes-jit-bug), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [PAC bypass](../../TOPICS.md#techniques-pac-bypass), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `aprr`, `jit-hardening`, `shellcode-less`, `jitsploitation` |
| **CVEs** | [CVE-2020-9802](https://www.cve.org/CVERecord?id=CVE-2020-9802), [CVE-2020-9870](https://www.cve.org/CVERecord?id=CVE-2020-9870), [CVE-2020-9910](https://www.cve.org/CVERecord?id=CVE-2020-9910) |
| **Series** | [JITSploitation](../../README.md#series-jitsploitation) — part 3 of 3 · ← [previous part](../../posts/2020/159-2020-09-jitsploitation-two.md) |
| **Original post** | https://projectzero.google/2020/09/jitsploitation-three.html |

## Summary

Bypassing iOS JIT hardening (APRR, PAC): shellcode-less exploitation, races, unprotected code pointers, Mach messages and signal handlers.

## Study checklist

- [ ] APRR and JIT write protection
- [ ] PAC in userspace
- [ ] Shellcode-less techniques

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. <sub>CTF / wargame · advanced</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>

## Read first

- [🔴 159 JITSploitation II: Getting Read/Write](../../posts/2020/159-2020-09-jitsploitation-two.md "JITSploitation II: Getting Read/Write")
- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")
- [🔴 133 Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md "Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution")
- [🔴 157 JITSploitation I: A JIT Bug](../../posts/2020/157-2020-09-jitsploitation-one.md "JITSploitation I: A JIT Bug")

## Read next (later posts that cite this one)

- [🔴 159 JITSploitation II: Getting Read/Write](../../posts/2020/159-2020-09-jitsploitation-two.md "JITSploitation II: Getting Read/Write")

<details><summary>Sections of the original post</summary>

- The Evolution of iOS JIT Hardenings
- APRR
- PAC
- Summary
- Bypassing The JIT Hardenings
- Shellcode-less Exploitation
- Race Conditions
- Unprotected Code Pointers
- Manipulating Mach Messages
- Abusing Signal Handlers
- Variants
- Summary
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)
- [Evolution of iOS mitigations](https://papers.put.as/papers/ios/2019/Siguza_-_Mitigations.pdf)

**Talk / slides / video**

- [Bulletproof JIT](https://www.blackhat.com/docs/us-16/materials/us-16-Krstic.pdf)
- [demonstrated in the past (YouTube)](https://youtu.be/a0yPYpmUpIA)

**Blog post / write-up**

- [Introducing the b3 jit compiler](https://webkit.org/blog/5852/introducing-the-b3-jit-compiler/)
- [Mach msg header](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/mach_msg_header.html)
- [Catch exception raise](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/catch_exception_raise.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/157-2020-09-jitsploitation-one.md) · [Next post →](../../posts/2020/159-2020-09-jitsploitation-two.md)
