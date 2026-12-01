# 233 · The Windows Registry Adventure #6: Kernel-mode objects

🇧🇷 [Leia em português](233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-04-16 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~75 min (17280 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `registry`, `hhive`, `cmhive`, `kcb`, `windows-registry-adventure` |
| **CVEs** | [CVE-2023-21748](https://www.cve.org/CVERecord?id=CVE-2023-21748), [CVE-2023-23420](https://www.cve.org/CVERecord?id=CVE-2023-23420), [CVE-2023-28271](https://www.cve.org/CVERecord?id=CVE-2023-28271), [CVE-2023-36404](https://www.cve.org/CVERecord?id=CVE-2023-36404), [CVE-2024-43452](https://www.cve.org/CVERecord?id=CVE-2024-43452), [CVE-2024-49114](https://www.cve.org/CVERecord?id=CVE-2024-49114) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 6 of 8 · ← [previous part](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md) · [next part](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md) → |
| **Original post** | https://projectzero.google/2025/04/the-windows-registry-adventure-6-kernel.html |

## Summary

Kernel structures of the Registry (_HHIVE, _CMHIVE, KCB, etc.), locks, dirty blocks and logs.

## Study checklist

- [ ] _HHIVE/_CMHIVE
- [ ] Key control blocks
- [ ] Synchronisation

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

## Read first

- [🟢 219 The Windows Registry Adventure #2: A brief history of the feature](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md "The Windows Registry Adventure #2: A brief history of the feature")
- [🟡 224 The Windows Registry Adventure #4: Hives and the registry layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md "The Windows Registry Adventure #4: Hives and the registry layout")
- [🟡 229 The Windows Registry Adventure #5: The regf file format](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md "The Windows Registry Adventure #5: The regf file format")

## Read next (later posts that cite this one)

- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")
- [🔴 236 The Windows Registry Adventure #8: Practical exploitation of hive memory corruption](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.md "The Windows Registry Adventure #8: Practical exploitation of hive memory corruption")

<details><summary>Sections of the original post</summary>

- Hive structures
- _HHIVE structure overview
- Signature
- Function pointers
- Hive load failure information
- Base block
- Synchronization locks
- Dirty blocks information
- Hive flags
- Log file information
- Hive version
- View map
- Cell maps
- _CMHIVE structure overview
- Key structures
- Key body
- Key control block
- Reference count
- Basic key information
- Cached data from the key node
- Extended flags
- Key body list
- KCB lock
- Transacted state
- Layered key state

</details>

## External references cited

**Talk / slides / video**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)

**Blog post / write-up**

- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [Locking your registry keys for fun and](https://www.tiraniddo.dev/2017/07/locking-your-registry-keys-for-fun-and.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/232-2025-03-blasting-past-webp.md) · [Next post →](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md)
