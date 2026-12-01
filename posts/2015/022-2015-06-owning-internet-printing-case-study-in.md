# 022 · Owning Internet Printing - A Case Study in Modern Software Exploitation

🇧🇷 [Leia em português](022-2015-06-owning-internet-printing-case-study-in.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-06-19 |
| **Author** | Neel Mehta |
| **Reading time** | ~20 min (4494 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Double free](../../TOPICS.md#bug_classes-double-free) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `cups`, `ipp`, `refcount`, `cupsd-conf` |
| **CVEs** | [CVE-2015-1158](https://www.cve.org/CVERecord?id=CVE-2015-1158), [CVE-2015-1159](https://www.cve.org/CVERecord?id=CVE-2015-1159) |
| **Original post** | https://projectzero.google/2015/06/owning-internet-printing-case-study-in.html |

## Summary

Neel Mehta exploits a reference count over-decrement in CUPS, building primitives and escaping restrictions until code execution via cupsd.conf, as a case study of modern exploitation against mitigations.

## Study checklist

- [ ] CUPS string allocation internals
- [ ] Reference count bugs (over-decrement)
- [ ] Logical exploitation: rewriting configuration (SetEnv)
- [ ] Why mitigations are not enough

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwnable.tw](https://pwnable.tw/) — Harder always-on wargame focused on heap exploitation and modern glibc. <sub>CTF / wargame · advanced</sub>
- [how2heap (shellphish)](https://github.com/shellphish/how2heap) — Small, runnable programs demonstrating every classic glibc heap exploitation technique. <sub>lab · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- Abstract
- Summary
- Background
- What is CUPS?
- CUPS String Allocation Internals
- Reference Count Over-Decrement Issue
- Proper IPP Attribute Teardown
- Improper Teardown - Reference Count Over-Decrement (CVE-2015-1158)
- Exploit Strategy
- ACL Implementation
- Use of the Basic Exploit Primitive
- Code Execution Via Changes to 'cupsd.conf'
- SetEnv Directives
- Seeding Library Files on Disk
- Background on IPP (really just HTTP)
- Attack Surface Reduction in CUPS
- XSS and IPP
- CUPS Template Basics
- A Reflected XSS in the Web Interface (CVE-2015-1159)
- Reaching Otherwise Unreachable Schedulers
- Factors Affecting Scope and Impact
- Vulnerability Lifetimes
- Printer Configuration
- Lack of Chroot, and Minimal Sandboxing
- Print Permissions

</details>

## External references cited

**Blog post / write-up**

- [cups.org/blog.php](http://www.cups.org/blog.php?L1082+I0+Q)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/021-2015-06-dude-wheres-my-heap.md) · [Next post →](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.md)
