# 229 · The Windows Registry Adventure #5: The regf file format

🇧🇷 [Leia em português](229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-12-19 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~90 min (20661 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `registry`, `regf`, `hive-format`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-35768](https://www.cve.org/CVERecord?id=CVE-2022-35768), [CVE-2022-37956](https://www.cve.org/CVERecord?id=CVE-2022-37956), [CVE-2022-37988](https://www.cve.org/CVERecord?id=CVE-2022-37988), [CVE-2022-38037](https://www.cve.org/CVERecord?id=CVE-2022-38037), [CVE-2023-21748](https://www.cve.org/CVERecord?id=CVE-2023-21748), [CVE-2023-38139](https://www.cve.org/CVERecord?id=CVE-2023-38139), [CVE-2024-26178](https://www.cve.org/CVERecord?id=CVE-2024-26178), [CVE-2024-43452](https://www.cve.org/CVERecord?id=CVE-2024-43452) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 5 of 8 · ← [previous part](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md) · [next part](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md) → |
| **Original post** | https://projectzero.google/2024/12/the-windows-registry-adventure-5-regf.html |

## Summary

Detailed description of the regf format (base block, bins, cells, keys, values, security descriptors), which represents the tree both on disk and in memory.

## Study checklist

- [ ] Base block and checksum
- [ ] Bins and cells
- [ ] Key/value structures

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟢 219 The Windows Registry Adventure #2: A brief history of the feature](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md "The Windows Registry Adventure #2: A brief history of the feature")
- [🟢 222 The Windows Registry Adventure #3: Learning resources](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md "The Windows Registry Adventure #3: Learning resources")
- [🟡 224 The Windows Registry Adventure #4: Hives and the registry layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md "The Windows Registry Adventure #4: Hives and the registry layout")

## Read next (later posts that cite this one)

- [🔴 233 The Windows Registry Adventure #6: Kernel-mode objects](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md "The Windows Registry Adventure #6: Kernel-mode objects")
- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")

<details><summary>Sections of the original post</summary>

- The hive structure: header, bins and cells
- Base block
- Sequence1, Sequence2
- Major, Minor
- RootCell
- Length
- Flags
- LastReorganizeTime
- CheckSum
- Other fields
- Bins
- Cells
- Cell indexes
- Cell types
- Overview of cell types
- Deep dive into each cell type
- Key nodes
- Link nodes
- Subkey indexes
- Security descriptors
- Key values and value lists
- The hive loading and sanitization process
- Self-healing properties
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Containerized registry hives in Windows](https://dfir.ru/2020/08/15/containerized-registry-hives-in-windows/)
- [What is the terminology for describing the various parts of the registry?](https://devblogs.microsoft.com/oldnewthing/20090204-00/?p=19263)
- [Syskey and sam](https://moyix.blogspot.com/2008/02/syskey-and-sam.html)
- [The uppercased hell](https://dfir.ru/2021/10/15/the-uppercased-hell/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md) · [Next post →](../../posts/2025/230-2025-01-windows-bug-class-accessing-trapped-com.md)
