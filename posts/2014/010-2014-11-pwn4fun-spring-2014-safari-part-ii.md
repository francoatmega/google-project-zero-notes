# 010 · pwn4fun Spring 2014 - Safari - Part II

🇧🇷 [Leia em português](010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-11-24 |
| **Author** | Ian Beer |
| **Reading time** | ~23 min (5285 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass), [ROP / JOP](../../TOPICS.md#techniques-rop), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `iokit`, `mach`, `mig`, `sandbox-kext`, `macf`, `pwn4fun` |
| **CVEs** | [CVE-2014-1372](https://www.cve.org/CVERecord?id=CVE-2014-1372), [CVE-2014-1373](https://www.cve.org/CVERecord?id=CVE-2014-1373), [CVE-2014-1376](https://www.cve.org/CVERecord?id=CVE-2014-1376), [CVE-2014-1377](https://www.cve.org/CVERecord?id=CVE-2014-1377), [CVE-2014-1379](https://www.cve.org/CVERecord?id=CVE-2014-1379), [CVE-2014-4394](https://www.cve.org/CVERecord?id=CVE-2014-4394), [CVE-2014-4395](https://www.cve.org/CVERecord?id=CVE-2014-4395), [CVE-2014-4398](https://www.cve.org/CVERecord?id=CVE-2014-4398) |
| **Series** | [pwn4fun Safari](../../README.md#series-pwn4fun-safari) — part 2 of 2 · ← [previous part](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md) |
| **Original post** | https://projectzero.google/2014/11/pwn4fun-spring-2014-safari-part-ii.html |

## Summary

Second part of the Safari exploit: explains the OS X process and sandbox model, Mach/IOKit/BSD fundamentals, and exploits a GPU driver that trusted a user-supplied C++ object pointer, using IOKit registry pointers to break KASLR and a kernel ROP chain that runs Calculator as root.

## Study checklist

- [ ] Sandbox.kext and sandbox policies (MACF)
- [ ] Mach IPC: ports, messages, MIG
- [ ] IOKit: user clients, external methods
- [ ] User-controlled vtable pointer in the kernel
- [ ] KASLR bypass via the IOKit registry
- [ ] Kernel ROP

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>

## Read first

- [🔴 002 pwn4fun Spring 2014 - Safari - Part I](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md "pwn4fun Spring 2014 - Safari - Part I")

## Read next (later posts that cite this one)

- [🟡 014 A Token’s Tale](../../posts/2015/014-2015-02-a-tokens-tale.md "A Token’s Tale")

<details><summary>Sections of the original post</summary>

- TL;DR
- Overview of part I
- Safari process model
- OS X sandboxing primitives
- Sandbox.kext and the OS X sandbox policy_ops
- Enumerating the attack surface of a sandboxed process
- Broadly speaking there are two aspects to consider when enumerating the attack surface reachable from within a particular sandbox on OS X:
- OS X kernel fundamentals
- BSD
- Mach
- IOKit
- Mach IPC
- Messages, ports and queues
- Mach messages
- Out-of-line memory
- Bi-directional messages
- Bootstrapping Mach IPC
- Launchd
- MIG
- IOKit
- Putting all that together
- Writing an IOKit fuzzer
- DYLD interposing
- IntelAccelerator bug
- SMEP/SMAP

</details>

## External references cited

**Paper / PDF**

- [The Apple Sandbox BHDC2011 Paper](http://reverse.put.as/wp-content/uploads/2011/06/The-Apple-Sandbox-BHDC2011-Paper.pdf)
- [Meder Kydyraliev Mining Mach Services within OS X Sandbox](http://2013.zeronights.org/includes/docs/Meder_Kydyraliev_-_Mining_Mach_Services_within_OS_X_Sandbox.pdf)
- [Apple Sandbox Guide v1.0](http://reverse.put.as/wp-content/uploads/2011/09/Apple-Sandbox-Guide-v1.0.pdf)
- [KUNCExecute](http://phrack.org/issues/66/16.html)

**Talk / slides / video**

- [Find your own ios kernel bug](http://www.slideshare.net/inggmartinez/find-your-own-ios-kernel-bug)

**Blog post / write-up**

- [Smep what is it and how to beat it on linux](http://vulnfactory.org/blog/2011/06/05/smep-what-is-it-and-how-to-beat-it-on-linux/)
- [Disarming the ios kernel](http://winocm.com/technical/2014/05/30/disarming-the-ios-kernel/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/009-2014-11-project-zero-patch-tuesday-roundup.md) · [Next post →](../../posts/2014/011-2014-12-internet-explorer-epm-sandbox-escape.md)
