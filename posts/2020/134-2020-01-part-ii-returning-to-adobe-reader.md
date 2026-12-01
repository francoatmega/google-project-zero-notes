# 134 · Part II: Returning to Adobe Reader symbols on macOS

🇧🇷 [Leia em português](134-2020-01-part-ii-returning-to-adobe-reader.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-01-30 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~11 min (2533 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin), [Fonts](../../TOPICS.md#components-fonts) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `adobe-reader`, `cooltype`, `mach-o`, `debug-symbols` |
| **CVEs** | [CVE-2019-8042](https://www.cve.org/CVERecord?id=CVE-2019-8042), [CVE-2019-8048](https://www.cve.org/CVERecord?id=CVE-2019-8048) |
| **Series** | [Adobe Reader symbols](../../README.md#series-adobe-reader-symbols) — part 2 of 2 · ← [previous part](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.md) |
| **Original post** | https://projectzero.google/2020/01/part-ii-returning-to-adobe-reader.html |

## Summary

Analyses symbols in Mach-O builds of Acrobat and uses them to understand CoolType bugs (CVE-2019-8048, 8042).

## Study checklist

- [ ] Mach-O and symbols
- [ ] Analysing CoolType bugs

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")
- [🟢 125 The story of Adobe Reader symbols](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.md "The story of Adobe Reader symbols")

<details><summary>Sections of the original post</summary>

- Review of core Acrobat Mach-O images
- Digging into the CoolType symbols
- Analyzing issue #1888 (CVE-2019-8048)
- Analyzing issue #1891 (CVE-2019-8042)
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md) · [Next post →](../../posts/2020/135-2020-02-several-months-in-life-of-part1.md)
