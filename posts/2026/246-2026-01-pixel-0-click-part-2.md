# 246 · A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave

🇧🇷 [Leia em português](246-2026-01-pixel-0-click-part-2.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-01-14 |
| **Author** | Seth Jenkins |
| **Reading time** | ~10 min (2399 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass), [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `pixel-9`, `bigwave`, `drivercartographer`, `mediacodec` |
| **Series** | [A 0-click exploit chain for the Pixel 9/10](../../README.md#series-pixel-0-click) — part 2 of 4 · ← [previous part](../../posts/2026/245-2026-01-pixel-0-click-part-1.md) · [next part](../../posts/2026/247-2026-01-pixel-0-click-part-3.md) → |
| **Original post** | https://projectzero.google/2026/01/pixel-0-click-part-2.html |

## Summary

From the mediacodec context, Seth Jenkins finds a bug in the /dev/bigwave driver, uses the leak-free KASLR trick and gets kernel R/W to complete the chain.

## Study checklist

- [ ] DriverCartographer and driver enumeration
- [ ] The BigWave bug
- [ ] Integrating the stages

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read first

- [🔴 245 A 0-click exploit chain for the Pixel 9 Part 1: Decoding Dolby](../../posts/2026/245-2026-01-pixel-0-click-part-1.md "A 0-click exploit chain for the Pixel 9 Part 1: Decoding Dolby")
- [🔴 215 Analyzing a Modern In-the-wild Android Exploit](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md "Analyzing a Modern In-the-wild Android Exploit")
- [🔴 220 Driving forward in Android drivers](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.md "Driving forward in Android drivers")
- [🔴 228 The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md "The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit")
- [🟡 240 Defeating KASLR by Doing Nothing at All](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md "Defeating KASLR by Doing Nothing at All")

<details><summary>Sections of the original post</summary>

- The (Very Short) Bug Hunt
- The Nicest Bug
- Defeating KASLR (by doing nothing at all)
- Creating an arbitrary read/write
- Integrating into the Dolby exploit
- Finalizing the exploit

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/245-2026-01-pixel-0-click-part-1.md) · [Next post →](../../posts/2026/247-2026-01-pixel-0-click-part-3.md)
