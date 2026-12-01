# 202 · RC4 Is Still Considered Harmful

🇧🇷 [Leia em português](202-2022-10-rc4-is-still-considered-harmful.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-10-27 |
| **Author** | James Forshaw |
| **Reading time** | ~17 min (3993 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Network stack & protocols](../../TOPICS.md#components-network), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Authentication bypass](../../TOPICS.md#techniques-auth-bypass) |
| **Keywords** | `kerberos`, `rc4`, `rc4-hmac`, `crypto` |
| **CVEs** | [CVE-2022-33647](https://www.cve.org/CVERecord?id=CVE-2022-33647), [CVE-2022-33679](https://www.cve.org/CVERecord?id=CVE-2022-33679) |
| **Original post** | https://projectzero.google/2022/10/rc4-is-still-considered-harmful.html |

## Summary

Bugs in Windows' RC4 Kerberos implementation allow authenticating as another user, with and without interception.

## Study checklist

- [ ] Kerberos encryption types
- [ ] RC4-HMAC weaknesses
- [ ] On-the-wire attacks

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

<details><summary>Sections of the original post</summary>

- Background
- Windows Kerberos Encryption Implementation
- Exploitation on the Wire (CVE-2022-33647)
- Exploitation without Interception (CVE-2022-33679)
- The Fixes

</details>

## External references cited

**Blog post / write-up**

- [A bit about kerberos](https://syfuhs.net/a-bit-about-kerberos)
- [Lessons in disabling rc4 in active directory](https://syfuhs.net/lessons-in-disabling-rc4-in-active-directory)
- [Kerberos Armoring (FAST)](https://syfuhs.net/kerberos-fast-armoring)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.md) · [Next post →](../../posts/2022/203-2022-11-gregor-samsa-exploiting-java-xml.md)
