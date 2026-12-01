# 240 · Defeating KASLR by Doing Nothing at All

🇧🇷 [Leia em português](240-2025-11-defeating-kaslr-by-doing-nothing-at-all.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-11-03 |
| **Author** | Seth Jenkins |
| **Reading time** | ~8 min (1778 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Android](../../TOPICS.md#platforms-android), [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass) |
| **Keywords** | `linear-map`, `arm64`, `pixel`, `physical-kaslr` |
| **Original post** | https://projectzero.google/2025/11/defeating-kaslr-by-doing-nothing-at-all.html |

## Summary

On Pixels, the kernel's physical address is not randomised and the linear map is predictable, allowing static virtual addresses to be computed without a leak.

## Study checklist

- [ ] The Linux linear mapping
- [ ] Physical vs. virtual randomisation
- [ ] Impact on ARM64 devices

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) — Classic blog series solving a kernel CTF challenge while adding one mitigation at a time (SMEP, SMAP, KPTI, KASLR). <sub>reading · intermediate</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read first

- [🔴 206 Exploiting CVE-2022-42703 - Bringing back the stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md "Exploiting CVE-2022-42703 - Bringing back the stack attack")

## Read next (later posts that cite this one)

- [🔴 246 A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave](../../posts/2026/246-2026-01-pixel-0-click-part-2.md "A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave")
- [🟢 247 A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?](../../posts/2026/247-2026-01-pixel-0-click-part-3.md "A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?")
- [🔴 253 A 0-click exploit chain for the Pixel 10: When a Door Closes, a Window Opens](../../posts/2026/253-2026-05-pixel-10-exploit.md "A 0-click exploit chain for the Pixel 10: When a Door Closes, a Window Opens")

<details><summary>Sections of the original post</summary>

- Introduction
- The Linux Linear Mapping
- Kernel physical address non-randomization
- Calculating static kernel virtual addresses
- Impact on devices with kernel physical address randomization
- The Prognosis
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.md) · [Next post →](../../posts/2025/241-2025-12-android-itw-dng.md)
