# 095 · Injecting Code into Windows Protected Processes using COM - Part 2

🇧🇷 [Leia em português](095-2018-11-injecting-code-into-windows-protected.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-11-30 |
| **Author** | James Forshaw |
| **Reading time** | ~19 min (4279 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `protected-processes`, `com-remoting`, `docallback`, `werfaultsecure` |
| **Series** | [Injecting Code into Windows Protected Processes](../../README.md#series-protected-processes-com) — part 2 of 2 · ← [previous part](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.md) |
| **Original post** | https://projectzero.google/2018/11/injecting-code-into-windows-protected.html |

## Summary

Extends the technique to full Protected Processes (PP-WindowsTCB) by abusing COM remoting internals (DoCallback) and WerFaultSecure.

## Study checklist

- [ ] COM remoting internals
- [ ] IRundown::DoCallback
- [ ] WerFaultSecure

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>

## Read first

- [🔴 011 Internet Explorer EPM Sandbox Escape CVE-2014-6350](../../posts/2014/011-2014-12-internet-explorer-epm-sandbox-escape.md "Internet Explorer EPM Sandbox Escape CVE-2014-6350")
- [🟡 087 Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.md "Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege")
- [🔴 092 Injecting Code into Windows Protected Processes using COM - Part 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.md "Injecting Code into Windows Protected Processes using COM - Part 1")

<details><summary>Sections of the original post</summary>

- Finding a New Target
- Digging into COM Remoting Internals
- Abusing DoCallback
- Using WerFaultSecure for its Original Purpose
- Putting it All Together
- Wrapping Up

</details>

## External references cited

**Paper / PDF**

- [NoSuchCon about PPL](http://www.nosuchcon.org/talks/2014/D3_05_Alex_ionescu_Breaking_protected_processes.pdf)

**Blog post / write-up**

- [Windows Defender System Guard](https://cloudblogs.microsoft.com/microsoftsecure/2018/04/19/introducing-windows-defender-system-guard-runtime-attestation/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/094-2018-10-heap-feng-shader-exploiting-swiftshader.md) · [Next post →](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.md)
