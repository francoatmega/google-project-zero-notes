# 192 · Racing against the clock -- hitting a tiny kernel race window

🇧🇷 [Leia em português](192-2022-03-racing-against-clock-hitting-tiny.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-03-24 |
| **Author** | Jann Horn |
| **Reading time** | ~28 min (6496 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `race-window`, `timers`, `cache-misses`, `scm-rights` |
| **CVEs** | [CVE-2021-0920](https://www.cve.org/CVERecord?id=CVE-2021-0920) |
| **Series** | [Linux kernel GC & SCM_RIGHTS race (CVE-2021-0920)](../../README.md#series-linux-gc-scm-rights) — part 1 of 2 · [next part](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.md) → |
| **Original post** | https://projectzero.google/2022/03/racing-against-clock-hitting-tiny.html |

## Summary

Jann Horn widens a kernel race window using cache misses, timer interrupts and large lists to reach reliability, measuring the results.

## Study checklist

- [ ] Race window widening techniques
- [ ] Timers and interrupts
- [ ] Statistical measurement

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 201 The quantum state of Linux kernel garbage collection CVE-2021-0920 (Part I)](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.md "The quantum state of Linux kernel garbage collection CVE-2021-0920 (Part I)")

<details><summary>Sections of the original post</summary>

- Introduction
- The bug
- The race
- Missing some cache
- An interruption
- Setting an alarm
- [Sidenote] Absolute timers: Not quite absolute
- A really big list of things to do
- Measuring race outcomes
- Results: Debian kernel, on Tiger Lake
- Results: Other kernel, on Skylake
- How important is the cache miss?
- But wait, those graphs make no sense!
- (No) surprise: clock speed matters
- Causing a UAF
- Conclusion(s)
- Appendix: How impatient are interrupts?

</details>

## External references cited

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)
- [Eviction set](https://www.cs.columbia.edu/~simha/spyjs.ccs15.pdf)
- [Intel SDM, Volume 3A](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-software-developer-vol-3a-part-1-manual.pdf#page=378)

**Blog post / write-up**

- [Anders Fogh's blogpost](https://dreamsofastone.blogspot.com/2016/02/row-hammer-java-script-and-mesi.html)
- [Gamozo Labs' Sushi Roll](https://gamozolabs.github.io/metrology/2019/08/19/sushi_roll.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/191-2022-02-a-walk-through-project-zero-metrics.md) · [Next post →](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md)
