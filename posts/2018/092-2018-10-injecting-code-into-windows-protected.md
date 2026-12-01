# 092 · Injecting Code into Windows Protected Processes using COM - Part 1

🇧🇷 [Leia em português](092-2018-10-injecting-code-into-windows-protected.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-10-16 |
| **Author** | James Forshaw |
| **Reading time** | ~21 min (4881 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Type confusion](../../TOPICS.md#bug_classes-type-confusion), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `ppl`, `protected-processes`, `ngen`, `knowndlls`, `code-integrity` |
| **CVEs** | [CVE-2018-8449](https://www.cve.org/CVERecord?id=CVE-2018-8449) |
| **Series** | [Injecting Code into Windows Protected Processes](../../README.md#series-protected-processes-com) — part 1 of 2 · [next part](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.md) → |
| **Original post** | https://projectzero.google/2018/10/injecting-code-into-windows-protected.html |

## Summary

Technique that combines several bugs to inject arbitrary code into a PPL-WindowsTCB process, involving NGEN and KnownDlls.

## Study checklist

- [ ] Protected Processes / PPL
- [ ] Code Integrity and signatures
- [ ] KnownDlls and section objects
- [ ] NGEN as a target

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>

## Read first

- [🔴 070 Exploiting .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.md "Exploiting .NET Managed DCOM")
- [🔴 074 Bypassing VirtualBox Process Hardening on Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.md "Bypassing VirtualBox Process Hardening on Windows")
- [🟡 087 Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.md "Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege")

## Read next (later posts that cite this one)

- [🔴 095 Injecting Code into Windows Protected Processes using COM - Part 2](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.md "Injecting Code into Windows Protected Processes using COM - Part 2")
- [🔴 230 Windows Bug Class: Accessing Trapped COM Objects with IDispatch](../../posts/2025/230-2025-01-windows-bug-class-accessing-trapped-com.md "Windows Bug Class: Accessing Trapped COM Objects with IDispatch")

<details><summary>Sections of the original post</summary>

- Background on Windows Protected Processes
- Finding New Targets
- Injecting Arbitrary Code Into NGEN
- KnownDlls and Protected Processes.
- Elevating to PPL-Windows TCB
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [Recon Montreal 2018](https://recon.cx/2018/montreal/)

**Blog post / write-up**

- [Windows Security Service Criteria](https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.md) · [Next post →](../../posts/2018/093-2018-10-deja-xnu.md)
