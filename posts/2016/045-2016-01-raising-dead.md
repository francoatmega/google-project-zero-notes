# 045 · Raising the Dead

🇧🇷 [Leia em português](045-2016-01-raising-dead.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-01-12 |
| **Author** | James Forshaw |
| **Reading time** | ~17 min (3989 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `terminal-services`, `sessions` |
| **Original post** | https://projectzero.google/2016/01/raising-dead.html |

## Summary

A Terminal Services bug that lets you "resurrect" other users' processes; it looks like DoS but Forshaw shows it is an exploitable EoP on multi-user systems.

## Study checklist

- [ ] Sessions and Terminal Services
- [ ] Reuse of process/session identifiers
- [ ] From apparent DoS to EoP

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- Terminal Services Background
- The Vulnerability
- Voodoo Magic
- Exploiting for Elevation of Privilege

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.md) · [Next post →](../../posts/2016/046-2016-02-racing-midi-messages-in-chrome.md)
