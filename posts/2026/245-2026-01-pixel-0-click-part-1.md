# 245 · A 0-click exploit chain for the Pixel 9 Part 1: Decoding Dolby

🇧🇷 [Leia em português](245-2026-01-pixel-0-click-part-1.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-01-14 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~46 min (10673 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click), [ROP / JOP](../../TOPICS.md#techniques-rop) |
| **Keywords** | `pixel-9`, `dolby`, `udc`, `e-ac-3`, `mediacodec`, `audio-transcription` |
| **CVEs** | [CVE-2025-36934](https://www.cve.org/CVERecord?id=CVE-2025-36934), [CVE-2025-49415](https://www.cve.org/CVERecord?id=CVE-2025-49415), [CVE-2025-54957](https://www.cve.org/CVERecord?id=CVE-2025-54957) |
| **Series** | [A 0-click exploit chain for the Pixel 9/10](../../README.md#series-pixel-0-click) — part 1 of 4 · [next part](../../posts/2026/246-2026-01-pixel-0-click-part-2.md) → |
| **Original post** | https://projectzero.google/2026/01/pixel-0-click-part-1.html |

## Summary

Automatic audio transcription makes the Dolby Unified Decoder a 0-click surface; Natalie exploits a bug (CVE-2025-54957) up to PC control in mediacodec.

## Study checklist

- [ ] 0-click surface from AI features
- [ ] Dolby UDC / E-AC-3
- [ ] Write-what-where and PC control

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 253 A 0-click exploit chain for the Pixel 10: When a Door Closes, a Window Opens](../../posts/2026/253-2026-05-pixel-10-exploit.md "A 0-click exploit chain for the Pixel 10: When a Door Closes, a Window Opens")

<details><summary>Sections of the original post</summary>

- The Dolby Unified Decoder
- The Bug
- Decoder Memory Layout
- Write what where?
- Extending the evo heap
- Controlling PC
- Non-contiguous Overwrites
- Overwriting payload_extra
- Calling Controllable Functions
- What’s the plan, (Seth and) Jann?
- The Exploit
- longmem
- 1_adjust_write_heap
- 2_adjust_write_heap_special
- 3_adjust_write_heap
- 4_adjust_write_heap_special
- 5_do_heap_write
- 6_write_pc
- 7_garbage
- 8_write_str_str
- 10_write_x0
- 12_write_x1
- 14_write_fopen
- 16_garbage to 23_garbage
- 24_write_str_str

</details>

## External references cited

**Paper / PDF**

- [Ts 102366v010401p](https://www.etsi.org/deliver/etsi_ts/102300_102399/102366/01.04.01_60/ts_102366v010401p.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/244-2025-12-windows-exploitation-techniques.md) · [Next post →](../../posts/2026/246-2026-01-pixel-0-click-part-2.md)
