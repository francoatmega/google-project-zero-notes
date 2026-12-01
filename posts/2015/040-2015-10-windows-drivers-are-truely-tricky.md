# 040 · Windows Drivers are True’ly Tricky

🇧🇷 [Leia em português](040-2015-10-windows-drivers-are-truely-tricky.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-10-15 |
| **Author** | James Forshaw |
| **Reading time** | ~11 min (2588 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Symbolic link abuse](../../TOPICS.md#techniques-symlink-abuse), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `truecrypt`, `dosdevices`, `drivers` |
| **Original post** | https://projectzero.google/2015/10/windows-drivers-are-truely-tricky.html |

## Summary

A TrueCrypt driver bug lets a normal user (or a low-integrity sandbox) remap the system drive and escalate to SYSTEM/kernel; explains DosDevices history and why a previous audit missed the bug.

## Study checklist

- [ ] DosDevices and drive letter mapping
- [ ] User context in drivers
- [ ] Auditing third-party drivers

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. <sub>tool · intermediate</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

## Read first

- [🟡 035 Windows 10^H^H Symbolic Link Mitigations](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations")

## Read next (later posts that cite this one)

- [🟡 055 A Shadow of our Former Self](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.md "A Shadow of our Former Self")

<details><summary>Sections of the original post</summary>

- The History of DosDevices
- Details of the Vulnerability
- Conclusions

</details>

## External references cited

**Paper / PDF**

- [ISec Final Open Crypto Audit Project TrueCrypt Security Assessment](https://opencryptoaudit.org/reports/iSec_Final_Open_Crypto_Audit_Project_TrueCrypt_Security_Assessment.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.md) · [Next post →](../../posts/2015/041-2015-11-hack-galaxy-hunting-bugs-in-samsung.md)
