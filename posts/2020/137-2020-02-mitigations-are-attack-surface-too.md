# 137 · Mitigations are attack surface, too

🇧🇷 [Leia em português](137-2020-02-mitigations-are-attack-surface-too.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-02-12 |
| **Author** | Jann Horn |
| **Reading time** | ~22 min (5014 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Winning races](../../TOPICS.md#techniques-race-winning), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `samsung`, `proca`, `vendor-kernel`, `upstream-patch-gap` |
| **CVEs** | [CVE-2018-17972](https://www.cve.org/CVERecord?id=CVE-2018-17972) |
| **Original post** | https://projectzero.google/2020/02/mitigations-are-attack-surface-too.html |

## Summary

A memory corruption bug in a Samsung security module (PROCA) in the Galaxy A50 kernel, with an (unstable) exploit and an old infoleak fixed upstream but not on the device.

## Study checklist

- [ ] Vendor kernel modifications
- [ ] Race conditions and widening the window
- [ ] Upstream patches not propagated

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read first

- [🔴 103 Taking a page from the kernel's book: A TLB issue in mremap()](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.md "Taking a page from the kernel's book: A TLB issue in mremap()")
- [🔴 127 Bad Binder: Android In-The-Wild Exploit](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.md "Bad Binder: Android In-The-Wild Exploit")

## Read next (later posts that cite this one)

- [🔴 151 The core of Apple is PPL: Breaking the XNU kernel's kernel](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md "The core of Apple is PPL: Breaking the XNU kernel's kernel")
- [🔴 156 MMS Exploit Part 5: Defeating Android ASLR, Getting RCE](../../posts/2020/156-2020-08-mms-exploit-part-5-defeating-aslr-getting-rce.md "MMS Exploit Part 5: Defeating Android ASLR, Getting RCE")
- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")

<details><summary>Sections of the original post</summary>

- Vendor-specific kernel modifications
- Samsung's "Process Authenticator" (PROCA)
- The subsystem
- Two logic bugs
- A memory safety bug
- Becoming authenticated
- Basic race scenario
- Widening the race window
- An unfixed infoleak from September 2018
- Figuring out where preemption occurred
- Bypassing PAN using the direct mapping of a user page
- Spraying the heap
- Getting arbitrary read/write
- Doing something useful with the read/write
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [gave a talk about (YouTube)](https://youtube.com/watch?v=MIJL5wLUtKE)

**Blog post / write-up**

- [The hashDoS attack at 28C3](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/events/4680.en.html)
- [What stable kernel should i use](http://www.kroah.com/log/blog/2018/08/24/what-stable-kernel-should-i-use/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/136-2020-02-several-months-in-life-of-part2.md) · [Next post →](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.md)
