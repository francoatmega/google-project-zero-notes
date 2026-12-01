# 214 · Summary: MTE As Implemented

🇧🇷 [Leia em português](214-2023-08-summary-mte-as-implemented.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-08-02 |
| **Author** | Mark Brand |
| **Reading time** | ~2 min (417 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Techniques** | [Memory tagging (MTE)](../../TOPICS.md#techniques-mte) |
| **Keywords** | `arm`, `conclusions`, `mte-as-implemented` |
| **Series** | [MTE As Implemented](../../README.md#series-mte-as-implemented) — part 4 of 5 · ← [previous part](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md) · [next part](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.md) → |
| **Original post** | https://projectzero.google/2023/08/summary-mte-as-implemented.html |

## Summary

Series conclusions: despite its limitations, MTE was the most promising path to improve C/C++ security in 2023, especially in SYNC mode.

## Study checklist

- [ ] Overall effectiveness of MTE
- [ ] Configuration recommendations

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>

## Read first

- [🔴 211 MTE As Implemented, Part 1: Implementation Testing](../../posts/2023/211-2023-08-mte-as-implemented-part-1.md "MTE As Implemented, Part 1: Implementation Testing")
- [🔴 212 MTE As Implemented, Part 2: Mitigation Case Studies](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md "MTE As Implemented, Part 2: Mitigation Case Studies")
- [🔴 213 MTE As Implemented, Part 3: The Kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md "MTE As Implemented, Part 3: The Kernel")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md) · [Next post →](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md)
