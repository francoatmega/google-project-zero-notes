# 114 · Down the Rabbit-Hole...

🇧🇷 [Leia em português](114-2019-08-down-rabbit-hole.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-08-13 |
| **Author** | Tavis Ormandy |
| **Reading time** | ~20 min (4685 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `ctf`, `msctf`, `text-services-framework`, `alpc`, `ctftool` |
| **Original post** | https://projectzero.google/2019/08/down-rabbit-hole.html |

## Summary

Tavis investigates the Windows CTF protocol (Text Services Framework) and finds it is an unauthenticated protocol that lets any process attack others, including privileged sessions; releases ctftool.

## Study checklist

- [ ] Text Services Framework / MSCTF
- [ ] ALPC and window messages
- [ ] No authentication between sessions
- [ ] The ctftool tool

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- It all seemed so clear..
- Uh, string messages?

</details>

## External references cited

**Talk / slides / video**

- [Vídeo no YouTube](https://www.youtube.com/watch?v=r3vrzzDpmhc)
- [Vídeo no YouTube](https://www.youtube.com/watch?v=quenNNqoDBs)

**Blog post / write-up**

- [blogger.com/u/1/null](https://www.blogger.com/u/1/null)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.md) · [Next post →](../../posts/2019/115-2019-08-the-many-possibilities-of-cve-2019-8646.md)
