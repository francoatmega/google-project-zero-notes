# 218 · The Windows Registry Adventure #1: Introduction and research results

🇧🇷 [Leia em português](218-2024-04-the-windows-registry-adventure-1.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-04-18 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~9 min (2018 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Code review / auditing](../../TOPICS.md#techniques-code-review), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `registry`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-34707](https://www.cve.org/CVERecord?id=CVE-2022-34707), [CVE-2022-34708](https://www.cve.org/CVERecord?id=CVE-2022-34708), [CVE-2022-35768](https://www.cve.org/CVERecord?id=CVE-2022-35768), [CVE-2022-37956](https://www.cve.org/CVERecord?id=CVE-2022-37956), [CVE-2022-37988](https://www.cve.org/CVERecord?id=CVE-2022-37988), [CVE-2022-37990](https://www.cve.org/CVERecord?id=CVE-2022-37990), [CVE-2022-38037](https://www.cve.org/CVERecord?id=CVE-2022-38037), [CVE-2023-23420](https://www.cve.org/CVERecord?id=CVE-2023-23420) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 1 of 8 · [next part](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md) → |
| **Original post** | https://projectzero.google/2024/04/the-windows-registry-adventure-1.html |

## Summary

Jurczyk audits the Windows Registry for 20 months: 39 bulletins / 50+ local EoP CVEs; introduction, motivation (a Bochs fuzzer) and exploitability.

## Study checklist

- [ ] The Registry as kernel attack surface
- [ ] Bug classes found
- [ ] Exploitability

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟡 054 A year of Windows kernel font fuzzing #2: the techniques](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md "A year of Windows kernel font fuzzing #2: the techniques")

## Read next (later posts that cite this one)

- [🔴 236 The Windows Registry Adventure #8: Practical exploitation of hive memory corruption](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.md "The Windows Registry Adventure #8: Practical exploitation of hive memory corruption")

<details><summary>Sections of the original post</summary>

- Research results
- Exploitability

</details>

## External references cited

**Talk / slides / video**

- [Slides](https://j00ru.vexillium.org/slides/2023/bluehat.pdf)
- [video recording (YouTube)](https://www.youtube.com/watch?v=8mJLe8sZki8)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.md) · [Next post →](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md)
