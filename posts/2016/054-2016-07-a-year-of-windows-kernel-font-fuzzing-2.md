# 054 · A year of Windows kernel font fuzzing #2: the techniques

🇧🇷 [Leia em português](054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-07-01 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~29 min (6561 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Fonts](../../TOPICS.md#components-fonts) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `bochs`, `truetype`, `opentype`, `corpus-minimisation`, `bugcheck` |
| **Series** | [A year of Windows kernel font fuzzing](../../README.md#series-windows-font-fuzzing) — part 2 of 2 · ← [previous part](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md) |
| **Original post** | https://projectzero.google/2016/07/a-year-of-windows-kernel-font-fuzzing-2.html |

## Summary

Details the techniques: corpus preparation, TTF/OTF mutation, generating TrueType programs, fuzzing the kernel inside Bochs, the client harness, bugcheck detection, reproduction and minimisation.

## Study checklist

- [ ] Building and minimising a corpus
- [ ] Mutating structured binary formats
- [ ] Generating TrueType hinting programs
- [ ] Kernel fuzzing in an emulator (Bochs)
- [ ] Crash minimisation

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/BrokenType](https://github.com/googleprojectzero/BrokenType) — TrueType/OpenType font fuzzing toolset (archived).

## Read first

- [🟢 052 A year of Windows kernel font fuzzing #1: the results](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md "A year of Windows kernel font fuzzing #1: the results")

## Read next (later posts that cite this one)

- [🟡 067 Notes on Windows Uniscribe Fuzzing](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.md "Notes on Windows Uniscribe Fuzzing")
- [🟡 218 The Windows Registry Adventure #1: Introduction and research results](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.md "The Windows Registry Adventure #1: Introduction and research results")

<details><summary>Sections of the original post</summary>

- Technical details
- Preparing the input corpus
- Mutating TTF & OTF
- Generating TTF programs
- Kernel fuzzing in Bochs
- The client harness
- Optimizing the system and detecting bugchecks
- Reproducing crashes
- Minimizing samples
- Future work
- Summary

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.md) · [Next post →](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.md)
