# 227 · Windows Tooling Updates: OleView.NET

🇧🇷 [Leia em português](227-2024-12-windows-tooling-updates-oleviewnet.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-12-12 |
| **Author** | James Forshaw |
| **Reading time** | ~13 min (3010 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `oleview-net`, `com`, `proxies` |
| **Original post** | https://projectzero.google/2024/12/windows-tooling-updates-oleviewnet.html |

## Summary

Improvements to OleView.NET for researching COM services: formatting interfaces, generating them from proxies and calling methods.

## Study checklist

- [ ] Researching the COM attack surface
- [ ] Proxies and interface definitions

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

## Read first

- [🟡 129 Calling Local Windows RPC Servers from .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.md "Calling Local Windows RPC Servers from .NET")

<details><summary>Sections of the original post</summary>

- Using the OleView.NET Tooling
- Researching COM Services
- Formatting Interfaces Definitions
- Genering Interfaces from a Proxy Definition
- Calling Interface Methods

</details>

## External references cited

**Talk / slides / video**

- [DCOM Research for Everyone!](https://github.com/tyranid/infosec-presentations/blob/master/Bluehat/2024/DCOM%2520Research%2520for%2520Everyone!.pdf)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools.v1](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools.v1)
- [Similar project](https://blog.exatrack.com/STUBborn/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.md) · [Next post →](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md)
