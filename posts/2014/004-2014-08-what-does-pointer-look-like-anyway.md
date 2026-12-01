# 004 · What does a pointer look like, anyway?

🇧🇷 [Leia em português](004-2014-08-what-does-pointer-look-like-anyway.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-08-21 |
| **Author** | Chris Evans |
| **Reading time** | ~3 min (731 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory), [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass) |
| **Keywords** | `flash`, `actionscript`, `image-decoding` |
| **CVEs** | [CVE-2014-0540](https://www.cve.org/CVERecord?id=CVE-2014-0540), [CVE-2014-0542](https://www.cve.org/CVERecord?id=CVE-2014-0542), [CVE-2014-0543](https://www.cve.org/CVERecord?id=CVE-2014-0543), [CVE-2014-0544](https://www.cve.org/CVERecord?id=CVE-2014-0544), [CVE-2014-0545](https://www.cve.org/CVERecord?id=CVE-2014-0545) |
| **Original post** | https://projectzero.google/2014/08/what-does-pointer-look-like-anyway.html |

## Summary

Shows uninitialized-pixel bugs in Flash image decoders that leak memory, and how to visualise the leaked memory as an image to recognise pointers and defeat ASLR.

## Study checklist

- [ ] Uninitialized memory in image decoding
- [ ] Memory disclosure to bypass ASLR
- [ ] Visually recognising pointer patterns
- [ ] ActionScript APIs to read canvas pixels

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/003-2014-07-mac-os-x-and-iphone-sandbox-escapes.md) · [Next post →](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.md)
