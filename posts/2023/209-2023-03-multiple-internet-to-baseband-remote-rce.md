# 209 · Multiple Internet to Baseband Remote Code Execution Vulnerabilities in Exynos Modems

🇧🇷 [Leia em português](209-2023-03-multiple-internet-to-baseband-remote-rce.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-03-16 |
| **Author** | Tim Willis |
| **Reading time** | ~3 min (762 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Firmware, TEE & baseband](../../TOPICS.md#components-firmware), [Messaging & video calls](../../TOPICS.md#components-messaging) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click) |
| **Keywords** | `exynos`, `baseband`, `modem`, `samsung`, `withheld-details` |
| **CVEs** | [CVE-2023-24033](https://www.cve.org/CVERecord?id=CVE-2023-24033), [CVE-2023-26072](https://www.cve.org/CVERecord?id=CVE-2023-26072), [CVE-2023-26073](https://www.cve.org/CVERecord?id=CVE-2023-26073), [CVE-2023-26074](https://www.cve.org/CVERecord?id=CVE-2023-26074), [CVE-2023-26075](https://www.cve.org/CVERecord?id=CVE-2023-26075), [CVE-2023-26496](https://www.cve.org/CVERecord?id=CVE-2023-26496), [CVE-2023-26497](https://www.cve.org/CVERecord?id=CVE-2023-26497), [CVE-2023-26498](https://www.cve.org/CVERecord?id=CVE-2023-26498) |
| **Original post** | https://projectzero.google/2023/03/multiple-internet-to-baseband-remote-rce.html |

## Summary

18 vulnerabilities in Exynos modems, four of which allow remote code execution with just a phone number; details withheld.

## Study checklist

- [ ] Baseband as an attack surface
- [ ] Disclosure with withheld details

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) — C-based firmware patching framework for Broadcom Wi-Fi chips — hands-on with the firmware attacked in Over The Air. <sub>tool · advanced</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- Affected devices
- Patch timelines
- Four vulnerabilities being withheld from disclosure
- Related vulnerabilities not being withheld
- Changelog

</details>

## External references cited

**Blog post / write-up**

- [Samsung Semiconductor's advisories](https://semiconductor.samsung.com/support/quality-support/product-security-updates/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/208-2023-01-exploiting-null-dereferences-in-linux.md) · [Next post →](../../posts/2023/210-2023-04-technical-report-into-intel-tdx.md)
