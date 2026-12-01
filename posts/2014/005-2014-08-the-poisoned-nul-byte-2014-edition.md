# 005 · The poisoned NUL byte, 2014 edition

🇧🇷 [Leia em português](005-2014-08-the-poisoned-nul-byte-2014-edition.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-08-25 |
| **Author** | Chris Evans |
| **Reading time** | ~15 min (3467 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [Privilege escalation](../../TOPICS.md#techniques-privesc), [Exploit reliability](../../TOPICS.md#techniques-exploit-reliability) |
| **Keywords** | `glibc`, `ptmalloc`, `off-by-one`, `poisoned-nul-byte`, `setuid`, `pkexec` |
| **Original post** | https://projectzero.google/2014/08/the-poisoned-nul-byte-2014-edition.html |

## Summary

Chris Evans revisits the classic "poisoned NUL byte" attack (an off-by-one that writes a single 0x00) on a real glibc bug found by Tavis Ormandy, showing it is exploitable for local root on 32-bit Linux despite being considered unexploitable.

## Study checklist

- [ ] Off-by-one NUL byte on the heap (malloc chunks)
- [ ] glibc ptmalloc metadata and chunk consolidation
- [ ] Local exploit against a setuid binary (pkexec)
- [ ] Deterministic heap grooming and ASLR on 32-bit
- [ ] Lesson: "unexploitable" is rarely true

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [how2heap (shellphish)](https://github.com/shellphish/how2heap) — Small, runnable programs demonstrating every classic glibc heap exploitation technique. <sub>lab · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🟡 006 Exploiting CVE-2014-0556 in Flash](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.md "Exploiting CVE-2014-0556 in Flash")
- [🔴 017 Exploiting the DRAM rowhammer bug to gain kernel privileges](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.md "Exploiting the DRAM rowhammer bug to gain kernel privileges")
- [🟡 018 Taming the wild copy: Parallel Thread Corruption](../../posts/2015/018-2015-03-taming-wild-copy-parallel-thread.md "Taming the wild copy: Parallel Thread Corruption")
- [🟡 024 What is a "good" memory corruption vulnerability?](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md "What is a 'good' memory corruption vulnerability?")
- [🔴 061 Chrome OS exploit: one byte overflow and symlinks](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.md "Chrome OS exploit: one byte overflow and symlinks")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/004-2014-08-what-does-pointer-look-like-anyway.md) · [Next post →](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.md)
