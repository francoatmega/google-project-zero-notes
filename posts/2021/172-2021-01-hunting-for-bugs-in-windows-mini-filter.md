# 172 · Hunting for Bugs in Windows Mini-Filter Drivers

🇧🇷 [Leia em português](172-2021-01-hunting-for-bugs-in-windows-mini-filter.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-01-14 |
| **Author** | James Forshaw |
| **Reading time** | ~37 min (8474 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `filter-manager`, `mini-filters`, `altitudes`, `io-callbacks` |
| **CVEs** | [CVE-2018-0877](https://www.cve.org/CVERecord?id=CVE-2018-0877), [CVE-2019-0836](https://www.cve.org/CVERecord?id=CVE-2019-0836), [CVE-2020-17103](https://www.cve.org/CVERecord?id=CVE-2020-17103), [CVE-2020-17134](https://www.cve.org/CVERecord?id=CVE-2020-17134), [CVE-2020-17136](https://www.cve.org/CVERecord?id=CVE-2020-17136), [CVE-2020-17139](https://www.cve.org/CVERecord?id=CVE-2020-17139) |
| **Original post** | https://projectzero.google/2021/01/hunting-for-bugs-in-windows-mini-filter.html |

## Summary

Forshaw's guide to the Filter Manager and mini-filters: registration, IO callbacks, how requests are handled and common bug classes, with examples.

## Study checklist

- [ ] Filter Manager and altitudes
- [ ] Pre/post operation callbacks
- [ ] Bug classes in filesystem filters
- [ ] Tools to enumerate filters

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

## Read first

- [🟡 073 Windows Exploitation Tricks: Arbitrary Directory Creation to Arbitrary File Read](../../posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.md "Windows Exploitation Tricks: Arbitrary Directory Creation to Arbitrary File Read")
- [🟡 108 Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.md "Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager")

## Read next (later posts that cite this one)

- [🟡 174 Windows Exploitation Tricks: Trapping Virtual Memory Access](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.md "Windows Exploitation Tricks: Trapping Virtual Memory Access")

<details><summary>Sections of the original post</summary>

- Filter Driver Implementation
- The Filter Manager and Mini-Filters
- Mini-Filter Registration
- Mini-Filter IO Request Operation Callbacks
- Handling IO Requests
- Pass the IO request unmodified
- Modify the IO request
- Modify the IO request response
- Complete the IO request with a success result
- Complete the IO request with an error result.
- Pass the IO request to a different file or device stack
- Mini-Filter Communication
- Device Object
- Filter Communication Ports
- Filter Callbacks
- Reparse Points
- Security Bug Classes
- Common and garden variety memory safety hazards
- Ignoring the RequestorMode Value
- Incorrect RequestorMode Check.
- Driver and Kernel IO Operation Mismatch
- Altitude sickness.
- Concurrency and Reentrancy
- Incorrect Forwarding of IO Operations
- Summary

</details>

## External references cited

**Talk / slides / video**

- [video (YouTube)](https://www.youtube.com/watch?v=puNkbSTQtXY)
- [Reverse Engineering and Bug Hunting On KMDF Drivers](https://ioactive.com/wp-content/uploads/2018/09/Reverse_Engineering_and_Bug_Hunting_On_KMDF_Drivers.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/171-2021-01-introducing-in-wild-series.md) · [Next post →](../../posts/2021/173-2021-01-the-state-of-state-machines.md)
