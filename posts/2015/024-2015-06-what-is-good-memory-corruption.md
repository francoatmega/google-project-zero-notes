# 024 · What is a "good" memory corruption vulnerability?

🇧🇷 [Leia em português](024-2015-06-what-is-good-memory-corruption.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-06-26 |
| **Author** | Chris Evans |
| **Reading time** | ~10 min (2375 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [Exploit reliability](../../TOPICS.md#techniques-exploit-reliability) |
| **Keywords** | `flash`, `theory`, `bug-quality` |
| **Original post** | https://projectzero.google/2015/06/what-is-good-memory-corruption.html |

## Summary

Opens a series on which kinds of memory corruption allow 100% reliable exploits, using a Flash bug (bug 324) as an example of a traditional exploit that is never fully reliable.

## Study checklist

- [ ] Exploit reliability
- [ ] Bug classes and their "value" to an attacker
- [ ] Linear heap overflow vs. other primitives
- [ ] Sources of non-determinism

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read first

- [🔴 002 pwn4fun Spring 2014 - Safari - Part I](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md "pwn4fun Spring 2014 - Safari - Part I")
- [🟡 005 The poisoned NUL byte, 2014 edition](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.md "The poisoned NUL byte, 2014 edition")
- [🟡 006 Exploiting CVE-2014-0556 in Flash](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.md "Exploiting CVE-2014-0556 in Flash")
- [🔴 015 (^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.md "(^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)")

## Read next (later posts that cite this one)

- [🟡 026 From inter to intra: gaining reliability](../../posts/2015/026-2015-07-from-inter-to-intra-gaining-reliability.md "From inter to intra: gaining reliability")
- [🟡 128 SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md "SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4")
- [🟡 234 Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md "Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages")

## External references cited

**Blog post / write-up**

- [Exploiting 64 bit linux like boss](http://scarybeastsecurity.blogspot.com/2013/02/exploiting-64-bit-linux-like-boss.html)
- [MWR Infosecurity’s blog post](https://labs.mwrinfosecurity.com/blog/2013/04/19/mwr-labs-pwn2own-2013-write-up---webkit-exploit/)
- [Cve 2015 3105 flash up to 1700188 and](http://malware.dontneedcoffee.com/2015/06/cve-2015-3105-flash-up-to-1700188-and.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.md) · [Next post →](../../posts/2015/025-2015-07-when-int-is-new-short.md)
