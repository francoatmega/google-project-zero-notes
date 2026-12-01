# 212 · MTE As Implemented, Part 2: Mitigation Case Studies

🇧🇷 [Leia em português](212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-08-02 |
| **Author** | Mark Brand |
| **Reading time** | ~6 min (1437 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Messaging & video calls](../../TOPICS.md#components-messaging) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [Memory tagging (MTE)](../../TOPICS.md#techniques-mte) |
| **Keywords** | `arm`, `chrome`, `binder`, `mojo`, `mte-as-implemented` |
| **Series** | [MTE As Implemented](../../README.md#series-mte-as-implemented) — part 2 of 5 · ← [previous part](../../posts/2023/211-2023-08-mte-as-implemented-part-1.md) · [next part](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md) → |
| **Original post** | https://projectzero.google/2023/08/mte-as-implemented-part-2-mitigation.html |

## Summary

Assesses how much MTE would hinder attackers in real scenarios: Chrome (JS to renderer, renderer to Mojo), Android (app to Binder, remote to messenger), distinguishing "hard" from probabilistic mitigation.

## Study checklist

- [ ] Threat models per attack surface
- [ ] Deterministic vs. probabilistic mitigation
- [ ] Impact on real chains

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>

## Read first

- [🔴 211 MTE As Implemented, Part 1: Implementation Testing](../../posts/2023/211-2023-08-mte-as-implemented-part-1.md "MTE As Implemented, Part 1: Implementation Testing")

## Read next (later posts that cite this one)

- [🔴 213 MTE As Implemented, Part 3: The Kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md "MTE As Implemented, Part 3: The Kernel")
- [🟢 214 Summary: MTE As Implemented](../../posts/2023/214-2023-08-summary-mte-as-implemented.md "Summary: MTE As Implemented")
- [🟢 217 First handset with MTE on the market](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.md "First handset with MTE on the market")

<details><summary>Sections of the original post</summary>

- Background
- How much would MTE hurt attackers?
- Chrome: Javascript -> Compromised Renderer
- Chrome: Compromised Renderer -> Mojo IPC Sandbox Escape
- Android: App -> Binder IPC Sandbox Escape
- Android: Remote -> Messaging App
- [1] A hard mitigation that does not provide deterministic protection, but which can be universally bypassed by the attacker "winning" a probabilistic condition, in the case of MTE (with 4 tag bits available, likely with one value reserved) this would probably imply a 1/15 chance of success.
- [2] A hard mitigation that does provide deterministic protection.

</details>

## External references cited

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)
- [Retrofitting temporal memory safety on c](https://security.googleblog.com/2022/05/retrofitting-temporal-memory-safety-on-c.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/211-2023-08-mte-as-implemented-part-1.md) · [Next post →](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md)
