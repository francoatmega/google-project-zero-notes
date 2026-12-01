# 126 · KTRW: The journey to build a debuggable iPhone

🇧🇷 [Leia em português](126-2019-10-ktrw-journey-to-build-debuggable-iphone.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-10-28 |
| **Author** | Brandon Azad |
| **Reading time** | ~31 min (7040 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `ktrw`, `ktrr`, `coresight`, `kernel-debugging`, `gdb-stub` |
| **Original post** | https://projectzero.google/2019/10/ktrw-journey-to-build-debuggable-iphone.html |

## Summary

Brandon Azad builds a kernel debugger for production iPhones using hardware debug registers and a KTRR bypass, for researchers without dev-fused devices.

## Study checklist

- [ ] KTRR and hardware mitigations
- [ ] ARM debug registers / CoreSight
- [ ] iBoot
- [ ] Kernel debugger with a GDB stub

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/ktrw](https://github.com/googleprojectzero/ktrw) — iOS kernel debugger for production iPhones (archived).

## Read first

- [🟢 116 A very deep dive into iOS Exploit chains found in the wild](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.md "A very deep dive into iOS Exploit chains found in the wild")
- [🟡 117 Implant Teardown](../../posts/2019/117-2019-08-implant-teardown.md "Implant Teardown")

## Read next (later posts that cite this one)

- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")
- [🔴 150 One Byte to rule them all](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md "One Byte to rule them all")
- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")

<details><summary>Sections of the original post</summary>

- The bootstrapping problem
- KTRR and other hardware mitigations
- The goals for a research iPhone
- iOS 10.1.1: The Yalu KTRR bypass
- iOS 11.1.2: Build your own iOS kernel debugger
- Researching iBoot
- All paths lead to debug registers
- Digging deeper
- Finding the registers
- Testing the debug registers
- More debugging features needed
- Bypassing KTRR
- KTRW
- Is this a security vulnerability?
- On research phones and SecureROM exploits
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [ARMv8 Architecture Reference Manual](https://static.docs.arm.com/ddi0487/ea/DDI0487E_a_armv8_arm.pdf?_ga=2.217107798.15093376.1567105706-274993115.1567105706)
- [Nailgun sp19](http://www.cs.wayne.edu/fengwei/paper/nailgun-sp19.pdf)
- [CoreSight Architecture Specification](https://static.docs.arm.com/ihi0029/e/coresight_v3_0_architecture_specification_IHI0029E.pdf)
- [DDI0480B coresight soc r1p0 trm](http://infocenter.arm.com/help/topic/com.arm.doc.ddi0480b/DDI0480B_coresight_soc_r1p0_trm.pdf)

**Blog post / write-up**

- [How to debug coresight basics part 1](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/how-to-debug-coresight-basics-part-1)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.md) · [Next post →](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.md)
