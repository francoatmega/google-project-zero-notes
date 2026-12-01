# 014 · A Token’s Tale

🇧🇷 [Leia em português](014-2015-02-a-tokens-tale.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-02-09 |
| **Author** | James Forshaw currently impersonating NT AUTHORITY |
| **Reading time** | ~15 min (3474 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Token abuse](../../TOPICS.md#techniques-token-abuse), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `tokens`, `impersonation`, `reporting` |
| **CVEs** | [CVE-2015-0002](https://www.cve.org/CVERecord?id=CVE-2015-0002) |
| **Original post** | https://projectzero.google/2015/02/a-tokens-tale_9.html |

## Summary

Starting from a Windows token impersonation bug, Forshaw shows why Project Zero invests in full proofs of concept: the reporting process, proving exploitability through experimentation, and turning a seemingly trivial bug into a real EoP.

## Study checklist

- [ ] Windows tokens and impersonation levels
- [ ] Reporting and writing a PoC
- [ ] Experimentation to prove exploitability
- [ ] EoP to SYSTEM

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 010 pwn4fun Spring 2014 - Safari - Part II](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.md "pwn4fun Spring 2014 - Safari - Part II")
- [🟡 012 Finding and exploiting ntpd vulnerabilities](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.md "Finding and exploiting ntpd vulnerabilities")
- [🔴 013 Exploiting NVMAP to escape the Chrome sandbox - CVE-2014-5332](../../posts/2015/013-2015-01-exploiting-nvmap-to-escape-chrome.md "Exploiting NVMAP to escape the Chrome sandbox - CVE-2014-5332")

<details><summary>Sections of the original post</summary>

- Reporting a Vulnerability
- Writing up a Report
- Proving Exploitability through Experimentation
- Developing a Proof of Concept
- Vulnerability Technical Details
- Proving Trivial Exploitation
- Improving the Proof-of-Concept
- Final Bit of Fun
- Conclusions

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/013-2015-01-exploiting-nvmap-to-escape-chrome.md) · [Next post →](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.md)
