# 201 · The quantum state of Linux kernel garbage collection CVE-2021-0920 (Part I)

🇧🇷 [Leia em português](201-2022-08-the-quantum-state-of-linux-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-08-10 |
| **Author** | Xingyu Jin |
| **Reading time** | ~21 min (4857 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux), [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `scm-rights`, `unix-sockets`, `garbage-collection`, `msg-peek` |
| **CVEs** | [CVE-2021-0920](https://www.cve.org/CVERecord?id=CVE-2021-0920), [CVE-2021-4083](https://www.cve.org/CVERecord?id=CVE-2021-4083) |
| **Series** | [Linux kernel GC & SCM_RIGHTS race (CVE-2021-0920)](../../README.md#series-linux-gc-scm-rights) — part 2 of 2 · ← [previous part](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.md) |
| **Original post** | https://projectzero.google/2022/08/the-quantum-state-of-linux-kernel.html |

## Summary

Analysis of the race bug in the Unix socket garbage collector (SCM_RIGHTS) exploited ITW on Android.

## Study checklist

- [ ] SCM_RIGHTS and fd passing
- [ ] Inflight counting and GC
- [ ] MSG_PEEK race

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 192 Racing against the clock -- hitting a tiny kernel race window](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.md "Racing against the clock -- hitting a tiny kernel race window")

<details><summary>Sections of the original post</summary>

- Overview of in-the-wild CVE-2021-0920 exploits
- Introduction
- What is SCM_RIGHTS?
- Sending
- Receiving
- Reference Counting and Inflight Counting
- Garbage Collection
- CVE-2021-0920 Root Cause Analysis
- recvmsg without MSG_PEEK flag
- recvmsg with MSG_PEEK flag
- recvmsg Examples
- UAF Scenario
- Patch Analysis
- CVE-2021-0920 was found in 2016
- Patch in 2021
- BUG_ON Added in 2017
- New Garbage Collection Discovered in 2021
- Part I Conclusion

</details>

## External references cited

**Project Zero RCA / material**

- [CVE 2021 0920](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-0920.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md) · [Next post →](../../posts/2022/202-2022-10-rc4-is-still-considered-harmful.md)
