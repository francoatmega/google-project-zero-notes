# 247 · A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?

🇧🇷 [Leia em português](247-2026-01-pixel-0-click-part-3.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-01-14 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~11 min (2523 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media), [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [Patch gap](../../TOPICS.md#techniques-patch-gap) |
| **Keywords** | `pixel-9`, `ecosystem`, `patch-propagation` |
| **CVEs** | [CVE-2025-36934](https://www.cve.org/CVERecord?id=CVE-2025-36934), [CVE-2025-54957](https://www.cve.org/CVERecord?id=CVE-2025-54957) |
| **Series** | [A 0-click exploit chain for the Pixel 9/10](../../README.md#series-pixel-0-click) — part 3 of 4 · ← [previous part](../../posts/2026/246-2026-01-pixel-0-click-part-2.md) · [next part](../../posts/2026/253-2026-05-pixel-10-exploit.md) → |
| **Original post** | https://projectzero.google/2026/01/pixel-0-click-part-3.html |

## Summary

Ecosystem problems: audio attack surface, discovery time, ease of exploitation and patch propagation; recommendations.

## Study checklist

- [ ] Patch propagation
- [ ] Recommendations for Android

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [like-dbg](https://github.com/0xricksanchez/like-dbg) — Dockerised framework to build any Linux kernel version and debug it in QEMU with GDB — ideal for reproducing kernel bugs. <sub>tool · intermediate</sub>

## Read first

- [🔴 246 A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave](../../posts/2026/246-2026-01-pixel-0-click-part-2.md "A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave")
- [🔴 215 Analyzing a Modern In-the-wild Android Exploit](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md "Analyzing a Modern In-the-wild Android Exploit")
- [🟢 217 First handset with MTE on the market](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.md "First handset with MTE on the market")
- [🔴 220 Driving forward in Android drivers](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.md "Driving forward in Android drivers")
- [🔴 228 The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md "The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit")
- [🟡 240 Defeating KASLR by Doing Nothing at All](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md "Defeating KASLR by Doing Nothing at All")

<details><summary>Sections of the original post</summary>

- Audio Attack Surface
- Bug Discovery Time Frames
- Ease of Exploitability
- Patch Timeframe
- Patch Propagation
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Dolby security advisory CVE 2025 54957 Oct 14 25](https://professional.dolby.com/siteassets/pdfs/dolby-security-advisory-CVE-2025-54957-Oct-14-25.pdf)

**Blog post / write-up**

- [Vulnerability disclosure policy](https://googleprojectzero.blogspot.com/p/vulnerability-disclosure-policy.html)
- [Queue hardening enhancements](https://android-developers.googleblog.com/2019/05/queue-hardening-enhancements.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/246-2026-01-pixel-0-click-part-2.md) · [Next post →](../../posts/2026/248-2026-01-windows-administrator-protection.md)
