# 058 · task_t considered harmful

🇧🇷 [Leia em português](058-2016-10-taskt-considered-harmful.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-10-25 |
| **Author** | Ian Beer |
| **Reading time** | ~18 min (4187 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `xnu`, `task-t`, `mach-ports`, `iokit`, `setuid`, `design-flaw` |
| **CVEs** | [CVE-2016-1757](https://www.cve.org/CVERecord?id=CVE-2016-1757) |
| **Original post** | https://projectzero.google/2016/10/taskt-considered-harmful.html |

## Summary

A design problem at the core of XNU: task_t pointers can dangle after execve of a privileged binary. Ian Beer shows exploits, Apple's mitigations and how to bypass them until the iOS 10.1 refactor.

## Study checklist

- [ ] Mach ports and task_t
- [ ] IOKit and task references
- [ ] Dangling task pointers after exec
- [ ] Iterative mitigations and bypasses

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🔴 049 Race you to the kernel!](../../posts/2016/049-2016-03-race-you-to-kernel.md "Race you to the kernel!")

## Read next (later posts that cite this one)

- [🟡 234 Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md "Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages")

<details><summary>Sections of the original post</summary>

- Some background on mach ports
- A low-level look at IOKit
- Checking the docs
- Creating a dangling task_t
- A first exploit
- Putting the exploit together
- Stepping back
- XNU’s Neither Unix Nor Mach
- Every task_t pointer is a potential security bug
- On the heap: rewriting the IOSurface exploit
- On the stack: exploiting task_threads
- Mitigations round 2
- Exploiting the 2nd round mitigations
- The final fix

</details>

## External references cited

**Blog post / write-up**

- [Changes to xnu mach ipc](https://robert.sesek.com/2014/1/changes_to_xnu_mach_ipc.html)
- [Interprocess communication on ios with mach messages](http://ddeville.me/2015/02/interprocess-communication-on-ios-with-mach-messages)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/057-2016-09-announcing-project-zero-prize.md) · [Next post →](../../posts/2016/059-2016-11-breaking-chain.md)
