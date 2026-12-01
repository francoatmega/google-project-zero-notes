# 007 · More Mac OS X and iPhone sandbox escapes and kernel bugs

🇧🇷 [Leia em português](007-2014-10-more-mac-os-x-and-iphone-sandbox.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-10-01 |
| **Author** | Ian Beer |
| **Reading time** | ~3 min (637 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Techniques** | [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Code review / auditing](../../TOPICS.md#techniques-code-review), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `iokit`, `xnu`, `kaslr` |
| **CVEs** | [CVE-2014-4394](https://www.cve.org/CVERecord?id=CVE-2014-4394), [CVE-2014-4395](https://www.cve.org/CVERecord?id=CVE-2014-4395), [CVE-2014-4396](https://www.cve.org/CVERecord?id=CVE-2014-4396), [CVE-2014-4397](https://www.cve.org/CVERecord?id=CVE-2014-4397), [CVE-2014-4399](https://www.cve.org/CVERecord?id=CVE-2014-4399), [CVE-2014-4400](https://www.cve.org/CVERecord?id=CVE-2014-4400), [CVE-2014-4401](https://www.cve.org/CVERecord?id=CVE-2014-4401), [CVE-2014-4403](https://www.cve.org/CVERecord?id=CVE-2014-4403) |
| **Original post** | https://projectzero.google/2014/10/more-mac-os-x-and-iphone-sandbox.html |

## Summary

Summary of bugs fixed in OS X 10.9.5/iOS 8 found through manual code audit and binary analysis: a KASLR bypass due to weak randomisation, IOKit bugs and sandbox escapes. Each item links the PoC on the tracker.

## Study checklist

- [ ] KASLR bypass via insufficient early-heap randomisation
- [ ] IOKit driver bugs reachable from the sandbox
- [ ] Manual code audit vs. binary analysis
- [ ] Using public PoCs for study

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🟡 012 Finding and exploiting ntpd vulnerabilities](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.md "Finding and exploiting ntpd vulnerabilities")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.md) · [Next post →](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.md)
