# 053 · How to Compromise the Enterprise Endpoint

🇧🇷 [Leia em português](053-2016-06-how-to-compromise-enterprise-endpoint.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-06-28 |
| **Author** | Tavis Ormandy |
| **Reading time** | ~7 min (1622 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Antivirus & security products](../../TOPICS.md#components-antivirus), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Stack overflow](../../TOPICS.md#bug_classes-stack-overflow), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `symantec`, `norton`, `unpackers`, `wormable`, `powerpoint` |
| **CVEs** | [CVE-2016-2208](https://www.cve.org/CVERecord?id=CVE-2016-2208) |
| **Original post** | https://projectzero.google/2016/06/how-to-compromise-enterprise-endpoint.html |

## Summary

Tavis publishes several "wormable" RCEs in the Symantec/Norton engine, including an unpacker running in the kernel and a stack overflow in PowerPoint parsing, exploitable just by sending a file.

## Study checklist

- [ ] Unpackers running with kernel privilege
- [ ] Stack buffer overflow in format parsers
- [ ] Heuristics (BloodHound) as attack surface
- [ ] Zero-interaction vectors (email, download)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟡 023 Analysis and Exploitation of an ESET Vulnerability](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.md "Analysis and Exploitation of an ESET Vulnerability")
- [🟢 038 Kaspersky: Mo Unpackers, Mo Problems.](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.md "Kaspersky: Mo Unpackers, Mo Problems.")
- [🟡 044 FireEye Exploitation: Project Zero’s Vulnerability of the Beast](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.md "FireEye Exploitation: Project Zero’s Vulnerability of the Beast")

<details><summary>Sections of the original post</summary>

- Posted by Tavis Ormandy.
- CVE-2016-2208: Vulnerability Details
- PowerPoint Stream Stack Buffer Overflow
- BloodHound Heuristics
- Exploitation
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Here](https://www.symantec.com/avcenter/reference/heuristc.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md) · [Next post →](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md)
