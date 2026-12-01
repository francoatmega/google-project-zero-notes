# 009 · Project Zero Patch Tuesday roundup, November 2014

🇧🇷 [Leia em português](009-2014-11-project-zero-patch-tuesday-roundup.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-11-19 |
| **Author** | Chris Evans |
| **Reading time** | ~3 min (749 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Browser](../../TOPICS.md#components-browser), [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `internet-explorer`, `epm`, `patch-tuesday` |
| **Original post** | https://projectzero.google/2014/11/project-zero-patch-tuesday-roundup.html |

## Summary

Overview of Project Zero bugs fixed in the November 2014 Patch Tuesday: Internet Explorer sandbox escapes (Forshaw), kernel bugs and more, with commentary on the vulnerability classes.

## Study checklist

- [ ] IE Enhanced Protected Mode sandbox escapes
- [ ] Windows EoP bug classes
- [ ] Reading advisories and linking them to technical reports

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.md) · [Next post →](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.md)
