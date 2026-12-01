# 043 · Between a Rock and a Hard Link

🇧🇷 [Leia em português](043-2015-12-between-rock-and-hard-link.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-12-04 |
| **Author** | James Forshaw |
| **Reading time** | ~8 min (1739 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Symbolic link abuse](../../TOPICS.md#techniques-symlink-abuse), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `ntfs`, `hard-links`, `mozilla-maintenance-service` |
| **CVEs** | [CVE-2015-4446](https://www.cve.org/CVERecord?id=CVE-2015-4446), [CVE-2015-4481](https://www.cve.org/CVERecord?id=CVE-2015-4481), [CVE-2015-6113](https://www.cve.org/CVERecord?id=CVE-2015-6113) |
| **Original post** | https://projectzero.google/2015/12/between-rock-and-hard-link.html |

## Summary

Explains NTFS hard links as a primitive for exploiting privileged file overwrites (e.g. the Mozilla Maintenance Service), and Microsoft's changes to limit their use from sandboxes.

## Study checklist

- [ ] NTFS hard links: pros and cons
- [ ] Privileged file overwrite
- [ ] Exploit in the Mozilla Maintenance Service

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. <sub>tool · intermediate</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Tools to test Windows symbolic link, mount point and oplock tricks (archived).

## Read first

- [🟡 035 Windows 10^H^H Symbolic Link Mitigations](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations")

## Read next (later posts that cite this one)

- [🔴 074 Bypassing VirtualBox Process Hardening on Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.md "Bypassing VirtualBox Process Hardening on Windows")
- [🟡 111 Windows Exploitation Tricks: Abusing the User-Mode Debugger](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.md "Windows Exploitation Tricks: Abusing the User-Mode Debugger")

<details><summary>Sections of the original post</summary>

- NTFS Hard Links
- Pros
- Cons
- Quick Exploit, Mozilla Maintenance Service
- So What’s Changed?
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [44con](http://44con.com/)

**Blog post / write-up**

- [Symboliclink testing tools](https://github.com/google/symboliclink-testing-tools)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.md) · [Next post →](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.md)
