# 230 · Windows Bug Class: Accessing Trapped COM Objects with IDispatch

🇧🇷 [Leia em português](230-2025-01-windows-bug-class-accessing-trapped-com.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-01-30 |
| **Author** | James Forshaw |
| **Reading time** | ~18 min (4150 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `idispatch`, `type-libraries`, `ppl`, `trapped-com-objects`, `bug-class` |
| **CVEs** | [CVE-2014-0257](https://www.cve.org/CVERecord?id=CVE-2014-0257), [CVE-2017-0211](https://www.cve.org/CVERecord?id=CVE-2017-0211), [CVE-2019-0555](https://www.cve.org/CVERecord?id=CVE-2019-0555) |
| **Original post** | https://projectzero.google/2025/01/windows-bug-class-accessing-trapped-com.html |

## Summary

COM objects reachable via IDispatch/type libraries can expose "trapped" server-side objects, enabling injection into protected processes.

## Study checklist

- [ ] IDispatch and type info
- [ ] Remoting and boundaries
- [ ] Protected process injection

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>

## Read first

- [🔴 070 Exploiting .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.md "Exploiting .NET Managed DCOM")
- [🔴 092 Injecting Code into Windows Protected Processes using COM - Part 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.md "Injecting Code into Windows Protected Processes using COM - Part 1")

<details><summary>Sections of the original post</summary>

- Where Does IDispatch Fits In?
- Protected Process Injection
- The Problem with Windows 11
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [Others](https://blog.slowerzs.net/posts/pplsystem/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md) · [Next post →](../../posts/2025/231-2025-01-windows-exploitation-tricks-trapping.md)
