# 185 · How a simple Linux kernel memory corruption bug can lead to complete system compromise

🇧🇷 [Leia em português](185-2021-10-how-simple-linux-kernel-memory.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-10-19 |
| **Author** | Jann Horn |
| **Reading time** | ~53 min (12093 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Cross-cache / page reuse](../../TOPICS.md#techniques-cross-cache), [Page table attacks](../../TOPICS.md#techniques-page-table) |
| **Keywords** | `tty`, `debian`, `slab-virtual`, `mitigations-analysis` |
| **Original post** | https://projectzero.google/2021/10/how-simple-linux-kernel-memory.html |

## Summary

Jann Horn exploits a locking bug (tty) on Debian and analyses, stage by stage, which current and potential mitigations would have stopped the attack.

## Study checklist

- [ ] Race/locking bug to UAF
- [ ] Page-level reuse (cross-cache)
- [ ] Mitigation analysis (SLAB_VIRTUAL etc.)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 017 Exploiting the DRAM rowhammer bug to gain kernel privileges](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.md "Exploiting the DRAM rowhammer bug to gain kernel privileges")
- [🔴 051 Exploiting Recursion in the Linux Kernel](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.md "Exploiting Recursion in the Linux Kernel")
- [🔴 090 A cache invalidation bug in Linux memory management](../../posts/2018/090-2018-09-a-cache-invalidation-bug-in-linux.md "A cache invalidation bug in Linux memory management")
- [🔴 137 Mitigations are attack surface, too](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.md "Mitigations are attack surface, too")
- [🔴 151 The core of Apple is PPL: Breaking the XNU kernel's kernel](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md "The core of Apple is PPL: Breaking the XNU kernel's kernel")

## Read next (later posts that cite this one)

- [🟢 205 Mind the Gap](../../posts/2022/205-2022-11-mind-the-gap.md "Mind the Gap")
- [🔴 206 Exploiting CVE-2022-42703 - Bringing back the stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md "Exploiting CVE-2022-42703 - Bringing back the stack attack")
- [🔴 213 MTE As Implemented, Part 3: The Kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md "MTE As Implemented, Part 3: The Kernel")
- [🔴 238 From Chrome renderer code exec to kernel with MSG_OOB](../../posts/2025/238-2025-08-from-chrome-renderer-code-exec-to-kernel.md "From Chrome renderer code exec to kernel with MSG_OOB")
- [🔴 239 Pointer leaks through pointer-keyed data structures](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.md "Pointer leaks through pointer-keyed data structures")

<details><summary>Sections of the original post</summary>

- An analysis of current and potential kernel security mitigations
- Introduction
- Background for the bug
- The bug
- Attack stages
- Attack stage: Freeing the object with multiple dangling references
- Discarded attack idea: Directly exploiting the UAF at the SLUB level
- Attack stage: Freeing the object's page to the page allocator
- Attack stage: Reallocating the victim page as a pagetable
- Defence
- Against bugs being reachable: Attack surface reduction
- Against bugs in source code: Compile-time locking validation
- Against bugs in source code: Global static locking analysis
- Against exploit primitives: Attack primitive reduction via syscall restrictions
- Against oops-based oracles: Lockout or panic on crash
- Against UAF access: Deterministic UAF mitigation
- Against UAF access: Probabilistic UAF mitigation; pointer leaks
- Against freeing SLUB pages: Preventing virtual address reuse beyond the slab
- After reallocation as pagetable: Structure layout randomization
- Control Flow Integrity
- Making important data readonly
- Conclusion
- TL;DR

</details>

## External references cited

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)

**Talk / slides / video**

- [Christoph Lameter's slab allocator overview talk from 2014](https://events.static.linuxfound.org/sites/events/files/slides/slaballocators.pdf)
- [LSSNA 2020 Jann Horn UAF Mitigation](https://static.sched.com/hosted_files/lssna2020/0b/LSSNA_2020_Jann_Horn_UAF_Mitigation.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=uE1w0Mxldwk)

**Blog post / write-up**

- [Security things in linux v5 7](https://outflux.net/blog/archives/2020/09/21/security-things-in-linux-v5-7/#v5.7-slub)
- [Introduction to memory unsafety for vps of engineering](https://alexgaynor.net/2019/aug/12/introduction-to-memory-unsafety-for-vps-of-engineering/)
- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Bpf portability and co re](https://facebookmicrosites.github.io/bpf/blog/2020/02/19/bpf-portability-and-co-re.html)
- [Microsoft's Checked C project](https://www.microsoft.com/en-us/research/project/checked-c/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.md) · [Next post →](../../posts/2021/186-2021-10-using-kerberos-for-authentication-relay.md)
