# 255 · Windows Exploitation Techniques: Dangling COM Object Registrations

🇧🇷 [Leia em português](255-2026-09-windows-dangling-com.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-09-21 |
| **Author** | James Forshaw |
| **Reading time** | ~7 min (1654 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `dangling-com-registration`, `crossdevice`, `custom-marshaling`, `incomplete-fix` |
| **CVEs** | [CVE-2026-50343](https://www.cve.org/CVERecord?id=CVE-2026-50343), [CVE-2026-66804](https://www.cve.org/CVERecord?id=CVE-2026-66804) |
| **Series** | [Windows Exploitation Tricks / Techniques](../../README.md#series-windows-exploitation-tricks) — part 10 of 10 · ← [previous part](../../posts/2025/244-2025-12-windows-exploitation-techniques.md) |
| **Original post** | https://projectzero.google/2026/09/windows-dangling-com.html |

## Summary

Abusing dangling COM registrations (CrossDevice, "Dark Elevator") and an incomplete fix (CVE-2026-66804) with custom marshaling.

## Study checklist

- [ ] COM registration and servers
- [ ] Custom marshaling
- [ ] Incomplete fixes

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

## Read first

- [🟡 244 Windows Exploitation Techniques: Winning Race Conditions with Path Lookups](../../posts/2025/244-2025-12-windows-exploitation-techniques.md "Windows Exploitation Techniques: Winning Race Conditions with Path Lookups")

<details><summary>Sections of the original post</summary>

- Abuse Custom COM Marshaling, Again
- Finding the Original Dangling COM Object Registration

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/254-2026-09-maccconc-race-condition.md) · [Next post →](../../posts/2026/256-2026-10-emergency-patching.md)
