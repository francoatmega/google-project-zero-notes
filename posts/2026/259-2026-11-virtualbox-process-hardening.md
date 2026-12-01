# 259 · VirtualBox Process Hardening on Windows 2026 Edition: What's a Single Bit Between Friends?

🇧🇷 [Leia em português](259-2026-11-virtualbox-process-hardening.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-11-23 |
| **Author** | James Forshaw |
| **Reading time** | ~13 min (3073 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass), [COM abuse](../../TOPICS.md#techniques-com-abuse) |
| **Keywords** | `virtualbox`, `process-hardening`, `dotnet`, `wdac`, `umci`, `ppl`, `wldp`, `anycpu` |
| **CVEs** | [CVE-2026-108398](https://www.cve.org/CVERecord?id=CVE-2026-108398), [CVE-2026-87268](https://www.cve.org/CVERecord?id=CVE-2026-87268) |
| **Series** | [VirtualBox process hardening](../../README.md#series-virtualbox-hardening) — part 2 of 2 · ← [previous part](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.md) |
| **Original post** | https://projectzero.google/2026/11/virtualbox-process-hardening.html |

## Summary

Forshaw revisits VirtualBox's process hardening on Windows: an AnyCPU .NET assembly makes the NtCreateSection hook return STATUS_INVALID_IMAGE_FORMAT, so .NET falls back to loading the file without the image checks. Clearing a single PE header bit extends the trick to bypass WDAC/UMCI on Windows 11 S Mode and inject into PPL processes.

## Study checklist

- [ ] .NET assembly loading (FlatImageLayout, Assembly::Load)
- [ ] VirtualBox DLL loader hooks (NtCreateSection)
- [ ] COM hijacking to load a .NET assembly
- [ ] WDAC, UMCI and the WLDP lockdown check
- [ ] Protected Process Light vs. Protected Process
- [ ] MSRC servicing criteria and disclosure

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. <sub>tool · intermediate</sub>

## Read first

- [🔴 074 Bypassing VirtualBox Process Hardening on Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.md "Bypassing VirtualBox Process Hardening on Windows")

<details><summary>Sections of the original post</summary>

- .NET Assembly Loading
- VirtualBox DLL Loading Hooks
- Attacking WDAC and Protected Processes
- Reporting to Microsoft
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [DotNetToJScript](https://github.com/tyranid/dotnettojscript)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/258-2026-11-disclosure-policy.md)
