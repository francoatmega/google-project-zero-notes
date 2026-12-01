# 055 · A Shadow of our Former Self

🇧🇷 [Leia em português](055-2016-08-a-shadow-of-our-former-self.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-08-16 |
| **Author** | James Forshaw |
| **Reading time** | ~8 min (1829 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Symbolic link abuse](../../TOPICS.md#techniques-symlink-abuse), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `object-manager`, `shadow-directories`, `resource-planting` |
| **CVEs** | [CVE-2016-3219](https://www.cve.org/CVERecord?id=CVE-2016-3219) |
| **Original post** | https://projectzero.google/2016/08/a-shadow-of-our-former-self.html |

## Summary

After the symlink mitigations, Forshaw shows an alternative: Object Manager shadow object directories, which allow redirecting object lookups and keep resource-planting bugs exploitable.

## Study checklist

- [ ] Shadow object directories
- [ ] Bypassing symbolic link mitigations
- [ ] Name lookup in the Object Manager

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Tools to test Windows symbolic link, mount point and oplock tricks (archived).

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")
- [🔴 031 One font vulnerability to rule them all #3: Windows 8.1 32-bit sandbox escape exploitation](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #3: Windows 8.1 32-bit sandbox escape exploitation")
- [🔴 034 One font vulnerability to rule them all #4: Windows 8.1 64-bit sandbox escape exploitation](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #4: Windows 8.1 64-bit sandbox escape exploitation")
- [🟡 035 Windows 10^H^H Symbolic Link Mitigations](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations")
- [🟡 040 Windows Drivers are True’ly Tricky](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.md "Windows Drivers are True’ly Tricky")

<details><summary>Sections of the original post</summary>

- Shadow Object Directories
- Double Trouble
- Behavioural Changes

</details>

## External references cited

**Talk / slides / video**

- [presentation (Vimeo)](https://vimeo.com/album/3416096/video/133002251)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md) · [Next post →](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.md)
