# 074 · Bypassing VirtualBox Process Hardening on Windows

🇧🇷 [Leia em português](074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-08-23 |
| **Author** | James Forshaw |
| **Reading time** | ~26 min (5926 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `virtualbox`, `process-hardening`, `dll-loading`, `code-integrity` |
| **CVEs** | [CVE-2017-10129](https://www.cve.org/CVERecord?id=CVE-2017-10129), [CVE-2017-10204](https://www.cve.org/CVERecord?id=CVE-2017-10204), [CVE-2017-3563](https://www.cve.org/CVERecord?id=CVE-2017-3563) |
| **Series** | [VirtualBox process hardening](../../README.md#series-virtualbox-hardening) — part 1 of 2 · [next part](../../posts/2026/259-2026-11-virtualbox-process-hardening.md) → |
| **Original post** | https://projectzero.google/2017/08/bypassing-virtualbox-process-hardening.html |

## Summary

Forshaw breaks VirtualBox's "process hardening" by exploiting the chain of trust in COM registration, user-mode DLL loading and kernel image loading.

## Study checklist

- [ ] Protecting a process from admin/user
- [ ] COM registration hijacking
- [ ] DLL loading behaviour
- [ ] Code integrity and image loading

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>

## Read first

- [🟡 043 Between a Rock and a Hard Link](../../posts/2015/043-2015-12-between-rock-and-hard-link.md "Between a Rock and a Hard Link")
- [🔴 070 Exploiting .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.md "Exploiting .NET Managed DCOM")

## Read next (later posts that cite this one)

- [🔴 092 Injecting Code into Windows Protected Processes using COM - Part 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.md "Injecting Code into Windows Protected Processes using COM - Part 1")
- [🔴 259 VirtualBox Process Hardening on Windows 2026 Edition: What's a Single Bit Between Friends?](../../posts/2026/259-2026-11-virtualbox-process-hardening.md "VirtualBox Process Hardening on Windows 2026 Edition: What's a Single Bit Between Friends?")

<details><summary>Sections of the original post</summary>

- Oracle VirtualBox Process Hardening
- Exploiting the Chain-of-Trust in COM Registration
- Exploiting User-Mode DLL Loading Behavior
- Exploiting Kernel-Mode Image Loading Behavior
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [Larimer VB2011](https://www.virusbulletin.com/uploads/pdf/conference_slides/2011/Larimer-VB2011.pdf)

**Blog post / write-up**

- [AppLocker bypass](http://subt0x10.blogspot.co.uk/2017/04/bypass-application-whitelisting-script.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.md) · [Next post →](../../posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.md)
