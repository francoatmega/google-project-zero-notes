# 178 · Who Contains the Containers?

🇧🇷 [Leia em português](178-2021-04-who-contains-containers.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-04-01 |
| **Author** | James Forshaw |
| **Reading time** | ~21 min (4926 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Symbolic link abuse](../../TOPICS.md#techniques-symlink-abuse), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `server-silos`, `windows-containers`, `container-escape` |
| **CVEs** | [CVE-2021-24096](https://www.cve.org/CVERecord?id=CVE-2021-24096), [CVE-2021-26864](https://www.cve.org/CVERecord?id=CVE-2021-26864), [CVE-2021-26865](https://www.cve.org/CVERecord?id=CVE-2021-26865), [CVE-2021-26891](https://www.cve.org/CVERecord?id=CVE-2021-26891) |
| **Original post** | https://projectzero.google/2021/04/who-contains-containers.html |

## Summary

Forshaw researches Windows Server Containers (silo) escapes and chains bugs to break out of the container, plus the process of getting them fixed.

## Study checklist

- [ ] Server Silos and isolation
- [ ] Kernel reverse engineering
- [ ] Container escape

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. <sub>tool · intermediate</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")

<details><summary>Sections of the original post</summary>

- Windows Containers Background
- Origins of the Research
- Research Process
- A Little Bit of Reverse Engineering
- Chaining the Exploits
- Getting the Issues Fixed
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [Windows Security Service Criteria](https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria)
- [What i learned from reverse engineering windows containers](https://unit42.paloaltonetworks.com/what-i-learned-from-reverse-engineering-windows-containers/)
- [Windows server containers vulnerabilities](https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/177-2021-03-in-wild-series-october-2020-0-day.md) · [Next post →](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.md)
