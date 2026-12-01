# 018 · Taming the wild copy: Parallel Thread Corruption

🇧🇷 [Leia em português](018-2015-03-taming-wild-copy-parallel-thread.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-03-19 |
| **Author** | Chris Evans |
| **Reading time** | ~10 min (2237 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Exploit reliability](../../TOPICS.md#techniques-exploit-reliability), [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `wild-copy`, `memcpy`, `flash`, `threads` |
| **Original post** | https://projectzero.google/2015/03/taming-wild-copy-parallel-thread.html |

## Summary

Shows how to exploit "wild copies" (memcpy with a huge length that looks like DoS only) by using concurrent corruption from another thread before the crash, applied to a real Flash bug.

## Study checklist

- [ ] Wild copy / memcpy with negative length
- [ ] Racing the copy with another thread that uses the corrupted data
- [ ] Historical example: Apache chunked encoding (2002)
- [ ] Techniques to avoid the copy segfault

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read first

- [🔴 002 pwn4fun Spring 2014 - Safari - Part I](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md "pwn4fun Spring 2014 - Safari - Part I")
- [🟡 005 The poisoned NUL byte, 2014 edition](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.md "The poisoned NUL byte, 2014 edition")
- [🔴 015 (^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.md "(^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)")

## Read next (later posts that cite this one)

- [🟡 027 Significant Flash exploit mitigations are live in v18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.md "Significant Flash exploit mitigations are live in v18.0.0.209")

## External references cited

**Paper / PDF**

- [This GIAC paper](http://www.giac.org/paper/gcih/361/port-80-apache-http-daemon-exploit/103818)
- [Eglibc exec.txt](http://sebug.net/paper/Exploits-Archives/2012-exploits/1208-exploits/eglibc-exec.txt)

**Blog post / write-up**

- [CESA 2006 004](http://scary.beasts.org/security/CESA-2006-004.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.md) · [Next post →](../../posts/2015/019-2015-04-a-tale-of-two-exploits.md)
