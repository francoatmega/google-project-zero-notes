# 248 · Bypassing Windows Administrator Protection

🇧🇷 [Leia em português](248-2026-01-windows-administrator-protection.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-01-26 |
| **Author** | James Forshaw |
| **Reading time** | ~20 min (4560 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `administrator-protection`, `uac`, `logon-sessions`, `dos-devices` |
| **Series** | [Windows Administrator Protection](../../README.md#series-administrator-protection) — part 1 of 3 · [next part](../../posts/2026/250-2026-02-windows-administrator-protection.md) → |
| **Original post** | https://projectzero.google/2026/26/windows-administrator-protection.html |

## Summary

An overview of Windows 11 25H2's new Administrator Protection and a bypass via logon sessions and creating a DOS device object directory.

## Study checklist

- [ ] Administrator Protection vs. UAC
- [ ] Logon sessions
- [ ] DOS device object directory

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

<details><summary>Sections of the original post</summary>

- The Problem Administration Protection is Trying to Solve
- Researching Administrator Protection
- Logon Sessions
- Creating a DOS Device Object Directory
- Bypassing Administrator Protection
- Final Thoughts

</details>

## External references cited

**Talk / slides / video**

- [here’s a video (YouTube)](https://www.youtube.com/watch?v=H03b0UaogVs)

**Blog post / write-up**

- [Administrator Protection](https://blogs.windows.com/windowsdeveloper/2025/05/19/enhance-your-application-security-with-administrator-protection/)
- [Exploiting environment variables in](https://www.tiraniddo.dev/2017/05/exploiting-environment-variables-in.html)
- [Reading your way around uac part 1](https://www.tiraniddo.dev/2017/05/reading-your-way-around-uac-part-1.html)
- [Administrator protection on windows 11](https://techcommunity.microsoft.com/blog/windows-itpro-blog/administrator-protection-on-windows-11/4303482)
- [Bypassing uac in most complex way](https://www.tiraniddo.dev/2022/03/bypassing-uac-in-most-complex-way.html)
- [Sudo on windows quick rundown](https://www.tiraniddo.dev/2024/02/sudo-on-windows-quick-rundown.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/247-2026-01-pixel-0-click-part-3.md) · [Next post →](../../posts/2026/249-2026-01-sound-barrier-2.md)
