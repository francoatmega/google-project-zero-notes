# 235 · The Windows Registry Adventure #7: Attack surface analysis

🇧🇷 [Leia em português](235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-05-23 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~104 min (24035 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Logic bug](../../TOPICS.md#bug_classes-logic-bug), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `registry`, `refcounting`, `self-healing`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-34707](https://www.cve.org/CVERecord?id=CVE-2022-34707), [CVE-2023-21772](https://www.cve.org/CVERecord?id=CVE-2023-21772), [CVE-2023-28248](https://www.cve.org/CVERecord?id=CVE-2023-28248), [CVE-2023-35356](https://www.cve.org/CVERecord?id=CVE-2023-35356), [CVE-2023-35382](https://www.cve.org/CVERecord?id=CVE-2023-35382), [CVE-2023-38139](https://www.cve.org/CVERecord?id=CVE-2023-38139), [CVE-2023-38154](https://www.cve.org/CVERecord?id=CVE-2023-38154), [CVE-2024-43641](https://www.cve.org/CVERecord?id=CVE-2024-43641) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 7 of 8 · ← [previous part](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md) · [next part](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.md) → |
| **Original post** | https://projectzero.google/2025/05/the-windows-registry-adventure-7-attack-surface.html |

## Summary

Security properties and attack surface of the Registry: manual refcounting, self-healing, OOM, partial success, complexity and entry points.

## Study checklist

- [ ] Recurring bug classes
- [ ] Entry points (hive loading, syscalls)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟡 084 Detecting Kernel Memory Disclosure – Whitepaper](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.md "Detecting Kernel Memory Disclosure – Whitepaper")
- [🔴 178 Who Contains the Containers?](../../posts/2021/178-2021-04-who-contains-containers.md "Who Contains the Containers?")
- [🟢 219 The Windows Registry Adventure #2: A brief history of the feature](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md "The Windows Registry Adventure #2: A brief history of the feature")
- [🟡 224 The Windows Registry Adventure #4: Hives and the registry layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md "The Windows Registry Adventure #4: Hives and the registry layout")
- [🟡 229 The Windows Registry Adventure #5: The regf file format](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md "The Windows Registry Adventure #5: The regf file format")
- [🔴 233 The Windows Registry Adventure #6: Kernel-mode objects](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md "The Windows Registry Adventure #6: Kernel-mode objects")

## Read next (later posts that cite this one)

- [🔴 236 The Windows Registry Adventure #8: Practical exploitation of hive memory corruption](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.md "The Windows Registry Adventure #8: Practical exploitation of hive memory corruption")

<details><summary>Sections of the original post</summary>

- Security properties
- Broad range of bug classes
- Manual reference counting
- Aggressive self-healing and recovery
- Unclear boundaries between hard and conventional format requirements
- Susceptibility to mishandling OOM conditions
- Susceptibility to mishandling partial successes
- Overall complexity introduced over time
- Entry points
- Hive loading
- App hives
- User hives and Mandatory User Profiles
- Log file parsing: .LOG/.LOG1/.LOG2
- Log file parsing: KTM logs
- Direct registry operations through standard syscalls
- Incorporating advanced features
- Predefined keys and symbolic links
- Registry virtualization
- Transactions
- Layered keys
- Alternative registry attack targets
- Drivers implementing registry callbacks
- Privileged registry clients: programs and drivers
- Vulnerability primitives
- Pool memory corruption

</details>

## External references cited

**Talk / slides / video**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)
- [Case study of recent Windows vulnerabilities](https://j00ru.vexillium.org/slides/2010/confidence.pdf)

**Blog post / write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Diagnosing why you cannot create a stable subkey under a volatile parent key](https://devblogs.microsoft.com/oldnewthing/20170525-00/?p=96225)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md) · [Next post →](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.md)
