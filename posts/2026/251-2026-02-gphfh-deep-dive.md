# 251 · A Deep Dive into the GetProcessHandleFromHwnd API

🇧🇷 [Leia em português](251-2026-02-gphfh-deep-dive.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-02-26 |
| **Author** | James Forshaw |
| **Reading time** | ~13 min (3103 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `getprocesshandlefromhwnd`, `ui-access`, `protected-processes` |
| **CVEs** | [CVE-2023-41772](https://www.cve.org/CVERecord?id=CVE-2023-41772) |
| **Series** | [Windows Administrator Protection](../../README.md#series-administrator-protection) — part 3 of 3 · ← [previous part](../../posts/2026/250-2026-02-windows-administrator-protection.md) |
| **Original post** | https://projectzero.google/2026/02/gphfh-deep-dive.html |

## Summary

History of the GetProcessHandleFromHwnd API (several versions) and how to abuse it to hijack a TCB protected process.

## Study checklist

- [ ] Window messages and process handles
- [ ] UI Access
- [ ] Protected Processes

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

## Read first

- [🟡 250 Bypassing Administrator Protection by Abusing UI Access](../../posts/2026/250-2026-02-windows-administrator-protection.md "Bypassing Administrator Protection by Abusing UI Access")

<details><summary>Sections of the original post</summary>

- The First Version
- The Second Version
- The Third Version
- The Latest Version
- Hijacking a TCB level Protected Process
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Blog post](https://googleprojectzero.blogspot.com/2018/11/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/250-2026-02-windows-administrator-protection.md) · [Next post →](../../posts/2026/252-2026-03-mutational-grammar-fuzzing.md)
