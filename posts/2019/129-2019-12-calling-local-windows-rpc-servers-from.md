# 129 · Calling Local Windows RPC Servers from .NET

🇧🇷 [Leia em português](129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-12-17 |
| **Author** | James Forshaw |
| **Reading time** | ~16 min (3742 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `rpc`, `alpc`, `ndr`, `ntobjectmanager`, `powershell`, `uac-bypass` |
| **Original post** | https://projectzero.google/2019/12/calling-local-windows-rpc-servers-from.html |

## Summary

Forshaw presents tools (NtObjectManager) that generate .NET RPC clients from local servers, with a UAC bypass example.

## Study checklist

- [ ] Local ALPC/RPC
- [ ] Parsing NDR interfaces
- [ ] PowerShell for research
- [ ] UAC bypass

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager and tools to analyse Windows sandboxes, tokens, RPC and COM.

## Read first

- [🟡 111 Windows Exploitation Tricks: Abusing the User-Mode Debugger](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.md "Windows Exploitation Tricks: Abusing the User-Mode Debugger")

## Read next (later posts that cite this one)

- [🟡 140 You Won't Believe what this One Line Change Did to the Chrome Sandbox](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.md "You Won't Believe what this One Line Change Did to the Chrome Sandbox")
- [🟡 187 Windows Exploitation Tricks: Relaying DCOM Authentication](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.md "Windows Exploitation Tricks: Relaying DCOM Authentication")
- [🟢 227 Windows Tooling Updates: OleView.NET](../../posts/2024/227-2024-12-windows-tooling-updates-oleviewnet.md "Windows Tooling Updates: OleView.NET")
- [🟡 250 Bypassing Administrator Protection by Abusing UI Access](../../posts/2026/250-2026-02-windows-administrator-protection.md "Bypassing Administrator Protection by Abusing UI Access")

<details><summary>Sections of the original post</summary>

- Background
- Has it Been Done Before?
- RPC View
- RPCForge
- SMBLibrary
- The Implementation
- Worked Example - UAC Bypass
- Overview
- Using PowerShell to Exploit
- Using RPC Clients from C#

</details>

## External references cited

**Paper / PDF**

- [Here](http://www.powerofcommunity.net/poc2019/James.pdf)
- [PacSec on Local RPC](https://pacsec.jp/psj17/PSJ2017_Rouault_Imbert_alpc_rpc_pacsec.pdf)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md) · [Next post →](../../posts/2020/130-2020-01-policy-and-disclosure-2020-edition.md)
