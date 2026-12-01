# 011 · Internet Explorer EPM Sandbox Escape CVE-2014-6350

🇧🇷 [Leia em português](011-2014-12-internet-explorer-epm-sandbox-escape.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-12-01 |
| **Author** | James Forshaw |
| **Reading time** | ~16 min (3737 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Browser](../../TOPICS.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [COM abuse](../../TOPICS.md#techniques-com-abuse), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `internet-explorer`, `epm`, `com`, `marshaling`, `ftm` |
| **CVEs** | [CVE-2014-6350](https://www.cve.org/CVERecord?id=CVE-2014-6350) |
| **Original post** | https://projectzero.google/2014/12/internet-explorer-epm-sandbox-escape.html |

## Summary

Forshaw explains an Internet Explorer Enhanced Protected Mode sandbox escape that abuses COM: interface marshaling, the free-threaded marshaler and building a fake vtable to get code execution in the broker.

## Study checklist

- [ ] COM threading models, apartments and marshaling
- [ ] Free-Threaded Marshaler (FTM)
- [ ] IE broker/sandbox architecture
- [ ] Leaking a per-process secret and a fake vtable

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>

## Read next (later posts that cite this one)

- [🔴 095 Injecting Code into Windows Protected Processes using COM - Part 2](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.md "Injecting Code into Windows Protected Processes using COM - Part 2")

<details><summary>Sections of the original post</summary>

- Posted by James Forshaw
- What Was the Vulnerability?
- Exploiting the Vulnerability
- COM Threading Models, Apartments and Interface Marshaling
- The Free-Threaded Marshaler
- Escaping the Sandbox
- Extract Per-Process Secret
- Constructing a Fake V-Table
- Marshaling an Object into Broker
- Wrapping it Up

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.md) · [Next post →](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.md)
