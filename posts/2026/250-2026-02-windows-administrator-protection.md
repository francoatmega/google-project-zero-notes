# 250 · Bypassing Administrator Protection by Abusing UI Access

🇧🇷 [Leia em português](250-2026-02-windows-administrator-protection.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-02-12 |
| **Author** | James Forshaw |
| **Reading time** | ~18 min (4111 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Token abuse](../../TOPICS.md#techniques-token-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `administrator-protection`, `ui-access`, `uipi`, `secure-directories` |
| **Series** | [Windows Administrator Protection](../../README.md#series-administrator-protection) — part 2 of 3 · ← [previous part](../../posts/2026/248-2026-01-windows-administrator-protection.md) · [next part](../../posts/2026/251-2026-02-gphfh-deep-dive.md) → |
| **Original post** | https://projectzero.google/2026/02/windows-administrator-protection.html |

## Summary

Root cause of 5 of the 9 Administrator Protection bypasses: the UI Access implementation, secure directories, shared profiles and token theft.

## Study checklist

- [ ] UI Access and UIPI
- [ ] Secure application directories
- [ ] Token stealing

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟡 248 Bypassing Windows Administrator Protection](../../posts/2026/248-2026-01-windows-administrator-protection.md "Bypassing Windows Administrator Protection")
- [🟡 129 Calling Local Windows RPC Servers from .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.md "Calling Local Windows RPC Servers from .NET")

<details><summary>Sections of the original post</summary>

- A Question of Accessibility
- Achieving Arbitrary UI Access Execution
- Bypassing the Secure Application Directory Check
- Repurposing an Existing Secure UI Access Executable
- Shared Profile and Environment
- Exploit RAiLaunchAdminProcess
- Access Token Stealing
- Silently Bypass Windows Administrator Protection
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Exploiting environment variables in](https://www.tiraniddo.dev/2017/05/exploiting-environment-variables-in.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/249-2026-01-sound-barrier-2.md) · [Next post →](../../posts/2026/251-2026-02-gphfh-deep-dive.md)
