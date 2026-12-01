# 213 · MTE As Implemented, Part 3: The Kernel

🇧🇷 [Leia em português](213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-08-02 |
| **Author** | Mark Brand |
| **Reading time** | ~4 min (991 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android), [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Memory tagging (MTE)](../../TOPICS.md#techniques-mte) |
| **Keywords** | `arm`, `kernel-mte`, `mte-as-implemented` |
| **Series** | [MTE As Implemented](../../README.md#series-mte-as-implemented) — part 3 of 5 · ← [previous part](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md) · [next part](../../posts/2023/214-2023-08-summary-mte-as-implemented.md) → |
| **Original post** | https://projectzero.google/2023/08/mte-as-implemented-part-3-kernel.html |

## Summary

Implications and specific problems of using MTE in the kernel (untagged accesses, allocators, special contexts).

## Study checklist

- [ ] MTE in the Linux kernel
- [ ] Kernel-specific limitations

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read first

- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")
- [🔴 199 The curious tale of a fake Carrier.app](../../posts/2022/199-2022-06-curious-case-carrier-app.md "The curious tale of a fake Carrier.app")
- [🔴 211 MTE As Implemented, Part 1: Implementation Testing](../../posts/2023/211-2023-08-mte-as-implemented-part-1.md "MTE As Implemented, Part 1: Implementation Testing")
- [🔴 212 MTE As Implemented, Part 2: Mitigation Case Studies](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md "MTE As Implemented, Part 2: Mitigation Case Studies")

## Read next (later posts that cite this one)

- [🟢 214 Summary: MTE As Implemented](../../posts/2023/214-2023-08-summary-mte-as-implemented.md "Summary: MTE As Implemented")

<details><summary>Sections of the original post</summary>

- Background
- Kernel-specific problems
- [1] A hard mitigation that does not provide deterministic protection, but which can be universally bypassed by the attacker "winning" a probabilistic condition, in the case of MTE (with 4 tag bits available, likely with one value reserved) this would probably imply a 1/15 chance of success.

</details>

## External references cited

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md) · [Next post →](../../posts/2023/214-2023-08-summary-mte-as-implemented.md)
