# 219 · The Windows Registry Adventure #2: A brief history of the feature

🇧🇷 [Leia em português](219-2024-04-the-windows-registry-adventure-2.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-04-18 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~10 min (2405 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Keywords** | `registry`, `history`, `windows-registry-adventure` |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 2 of 8 · ← [previous part](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.md) · [next part](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md) → |
| **Original post** | https://projectzero.google/2024/04/the-windows-registry-adventure-2.html |

## Summary

The evolution of the Windows Registry from Windows 3.1 to today, essential for understanding design decisions.

## Study checklist

- [ ] Windows 3.1/NT/95
- [ ] Evolution and compatibility

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

## Read first

- [🟡 218 The Windows Registry Adventure #1: Introduction and research results](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.md "The Windows Registry Adventure #1: Introduction and research results")

## Read next (later posts that cite this one)

- [🟢 222 The Windows Registry Adventure #3: Learning resources](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md "The Windows Registry Adventure #3: Learning resources")
- [🟡 224 The Windows Registry Adventure #4: Hives and the registry layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md "The Windows Registry Adventure #4: Hives and the registry layout")
- [🟡 229 The Windows Registry Adventure #5: The regf file format](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md "The Windows Registry Adventure #5: The regf file format")
- [🔴 233 The Windows Registry Adventure #6: Kernel-mode objects](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md "The Windows Registry Adventure #6: Kernel-mode objects")
- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")

<details><summary>Sections of the original post</summary>

- Windows 3.1
- Windows NT 3.1, 3.5 and 3.51
- Windows 95
- Windows NT 4.0
- Modern times

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.md) · [Next post →](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.md)
