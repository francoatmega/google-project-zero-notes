# 108 · Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager

🇧🇷 [Leia em português](108-2019-03-windows-kernel-logic-bug-class-access.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-03-14 |
| **Author** | James Forshaw |
| **Reading time** | ~22 min (5041 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `previousmode`, `requestormode`, `io-manager`, `irp`, `drivers`, `bug-class` |
| **CVEs** | [CVE-2016-3219](https://www.cve.org/CVERecord?id=CVE-2016-3219), [CVE-2018-0749](https://www.cve.org/CVERecord?id=CVE-2018-0749) |
| **Original post** | https://projectzero.google/2019/03/windows-kernel-logic-bug-class-access.html |

## Summary

Forshaw describes a bug class in Windows drivers: trusting PreviousMode/RequestorMode when IO requests are started by the kernel on behalf of a user, leading to EoP; examples in WS2IFSL and NPFS.

## Study checklist

- [ ] PreviousMode and access checks
- [ ] IRPs and the IO Manager
- [ ] Receivers vs. initiators
- [ ] Joint work with Microsoft

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

## Read first

- [🟡 035 Windows 10^H^H Symbolic Link Mitigations](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations")

## Read next (later posts that cite this one)

- [🟡 124 Windows‌ ‌Exploitation‌ ‌Tricks:‌ ‌Spoofing‌ ‌Named‌ ‌Pipe‌ ‌Client‌ ‌PID‌](../../posts/2019/124-2019-09-windows-exploitation-tricks-spoofing.md "Windows‌ ‌Exploitation‌ ‌Tricks:‌ ‌Spoofing‌ ‌Named‌ ‌Pipe‌ ‌Client‌ ‌PID‌")
- [🟡 172 Hunting for Bugs in Windows Mini-Filter Drivers](../../posts/2021/172-2021-01-hunting-for-bugs-in-windows-mini-filter.md "Hunting for Bugs in Windows Mini-Filter Drivers")

<details><summary>Sections of the original post</summary>

- Technical Background
- Previous Access Mode
- IO Manager Access Checking
- IO Device Parsing
- Defining the Bug Class
- Examples
- Receivers
- WS2IFSL
- NPFS
- Initiators
- NTOSKRNL NtSetInformationFile FileRenameInformation Class
- SMBv2 Server Driver
- Next Steps
- Conclusions

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.md) · [Next post →](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.md)
