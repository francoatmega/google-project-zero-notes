# 035 · Windows 10^H^H Symbolic Link Mitigations

🇧🇷 [Leia em português](035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-08-25 |
| **Author** | James Forshaw |
| **Reading time** | ~7 min (1643 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Filesystem](../../TOPICS.md#components-filesystem), [Sandbox](../../TOPICS.md#components-sandbox), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Symbolic link abuse](../../TOPICS.md#techniques-symlink-abuse), [Privilege escalation](../../TOPICS.md#techniques-privesc), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `symbolic-links`, `object-manager`, `registry`, `mount-points`, `junctions` |
| **CVEs** | [CVE-2014-0568](https://www.cve.org/CVERecord?id=CVE-2014-0568), [CVE-2014-6322](https://www.cve.org/CVERecord?id=CVE-2014-6322), [CVE-2015-0055](https://www.cve.org/CVERecord?id=CVE-2015-0055), [CVE-2015-2428](https://www.cve.org/CVERecord?id=CVE-2015-2428), [CVE-2015-2429](https://www.cve.org/CVERecord?id=CVE-2015-2429), [CVE-2015-2430](https://www.cve.org/CVERecord?id=CVE-2015-2430) |
| **Original post** | https://projectzero.google/2015/08/windows-10hh-symbolic-link-mitigations.html |

## Summary

Forshaw describes Windows symbolic link types (Object Manager, registry, NTFS mount points), how they are used in EoP/sandbox escape attacks, and the mitigations Microsoft introduced.

## Study checklist

- [ ] Object Manager symbolic links
- [ ] Registry key symbolic links
- [ ] NTFS mount points / junctions
- [ ] TOCTOU and resource planting
- [ ] Mitigations for sandboxed processes

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Tools to test Windows symbolic link, mount point and oplock tricks (archived).

## Read next (later posts that cite this one)

- [🟡 040 Windows Drivers are True’ly Tricky](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.md "Windows Drivers are True’ly Tricky")
- [🟡 043 Between a Rock and a Hard Link](../../posts/2015/043-2015-12-between-rock-and-hard-link.md "Between a Rock and a Hard Link")
- [🟡 055 A Shadow of our Former Self](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.md "A Shadow of our Former Self")
- [🟢 059 Breaking the Chain](../../posts/2016/059-2016-11-breaking-chain.md "Breaking the Chain")
- [🟡 108 Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.md "Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager")

<details><summary>Sections of the original post</summary>

- Quick Overview of Windows Symbolic Link Support
- Object Manager Symbolic Links
- Registry Key Symbolic Links
- NTFS Mount Points
- Technical Details of Mitigations
- Registry Key Symbolic Link Mitigation (CVE-2015-2429)
- Object Manager Symbolic Link Mitigation (CVE-2015-2428)
- NTFS Mount Point Mitigation (CVE-2015-2430)
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [presentation (Vimeo)](https://vimeo.com/album/3416096/video/133002251)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.md) · [Next post →](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.md)
