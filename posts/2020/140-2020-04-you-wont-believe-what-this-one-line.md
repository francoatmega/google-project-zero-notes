# 140 · You Won't Believe what this One Line Change Did to the Chrome Sandbox

🇧🇷 [Leia em português](140-2020-04-you-wont-believe-what-this-one-line.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-04-21 |
| **Author** | James Forshaw |
| **Reading time** | ~20 min (4580 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Kernel](../../TOPICS.md#components-kernel), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `restricted-tokens`, `chrome-gpu-sandbox` |
| **CVEs** | [CVE-2020-0981](https://www.cve.org/CVERecord?id=CVE-2020-0981) |
| **Original post** | https://projectzero.google/2020/04/you-wont-believe-what-this-one-line.html |

## Summary

A Windows kernel change about restricted tokens made it possible to escape Chrome's GPU sandbox.

## Study checklist

- [ ] Restricted tokens
- [ ] The Chromium sandbox on Windows
- [ ] Dependence on the OS

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>

## Read first

- [🟡 020 In-Console-Able](../../posts/2015/020-2015-05-in-console-able.md "In-Console-Able")
- [🟡 048 Exploiting a Leaked Thread Handle](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.md "Exploiting a Leaked Thread Handle")
- [🟡 129 Calling Local Windows RPC Servers from .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.md "Calling Local Windows RPC Servers from .NET")

## Read next (later posts that cite this one)

- [🟡 143 FF Sandbox Escape (CVE-2020-12388)](../../posts/2020/143-2020-06-ff-sandbox-escape-cve-2020-12388.md "FF Sandbox Escape (CVE-2020-12388)")

<details><summary>Sections of the original post</summary>

- Posted by James Forshaw, Project Zero
- Background to the Issue
- Escaping the Sandbox
- Wrapping Up

</details>

## External references cited

**Blog post / write-up**

- [Windows code injection bypassing cig](https://www.tiraniddo.dev/2019/08/windows-code-injection-bypassing-cig.html)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/139-2020-04-tfw-you-get-really-excited-you-patch.md) · [Next post →](../../posts/2020/141-2020-04-fuzzing-imageio.md)
