# 224 · The Windows Registry Adventure #4: Hives and the registry layout

🇧🇷 [Leia em português](224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-10-25 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~40 min (9193 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `registry`, `hives`, `app-hives`, `windows-registry-adventure` |
| **CVEs** | [CVE-2023-35356](https://www.cve.org/CVERecord?id=CVE-2023-35356), [CVE-2023-35633](https://www.cve.org/CVERecord?id=CVE-2023-35633), [CVE-2024-26181](https://www.cve.org/CVERecord?id=CVE-2024-26181) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 4 of 8 · ← [previous part](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md) · [next part](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md) → |
| **Original post** | https://projectzero.google/2024/10/the-windows-registry-adventure-4-hives.html |

## Summary

High- and low-level view of the Registry layout: hives, the hive list, memory mappings, hive loading, privileges and mount points.

## Study checklist

- [ ] Hives and root keys
- [ ] Hive loading
- [ ] Mount points and app hives

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>

## Read first

- [🟢 219 The Windows Registry Adventure #2: A brief history of the feature](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md "The Windows Registry Adventure #2: A brief history of the feature")
- [🟢 222 The Windows Registry Adventure #3: Learning resources](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md "The Windows Registry Adventure #3: Learning resources")

## Read next (later posts that cite this one)

- [🟡 229 The Windows Registry Adventure #5: The regf file format](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md "The Windows Registry Adventure #5: The regf file format")
- [🔴 233 The Windows Registry Adventure #6: Kernel-mode objects](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md "The Windows Registry Adventure #6: Kernel-mode objects")
- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")

<details><summary>Sections of the original post</summary>

- The high-level view
- The low-level view
- Hive files
- The hive list and memory mappings
- Default system hives
- Hive operations
- Loading hives
- Standard hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Application hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Differencing hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [Windows Internals](https://www.microsoftpressstore.com/store/windows-internals-part-2-9780135462331)
- [The .Default user is not the default user](https://devblogs.microsoft.com/oldnewthing/20070302-00/?p=27783)
- [Silent Exploit Mitigations for the 1%](https://www.tiraniddo.dev/2020/05/silent-exploit-mitigations-for-1.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/223-2024-10-effective-fuzzing-dav1d-case-study.md) · [Next post →](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md)
