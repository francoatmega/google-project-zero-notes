# 180 · Designing sockfuzzer, a network syscall fuzzer for XNU

🇧🇷 [Leia em português](180-2021-04-designing-sockfuzzer-network-syscall.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-04-22 |
| **Author** | Ned Williamson |
| **Reading time** | ~44 min (10030 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `sockfuzzer`, `xnu`, `libfuzzer`, `protobuf`, `userland-port` |
| **CVEs** | [CVE-2019-8605](https://www.cve.org/CVERecord?id=CVE-2019-8605) |
| **Original post** | https://projectzero.google/2021/04/designing-sockfuzzer-network-syscall.html |

## Summary

Ned Williamson compiles XNU's networking code in userspace to fuzz it with libFuzzer: boot, allocation, user memory access, threads, randomness and packet delivery.

## Study checklist

- [ ] Porting a kernel to userland for fuzzing
- [ ] Stubbing subsystems
- [ ] Structured fuzzing (protobuf)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) — XNU network stack fuzzer running in userspace (archived).

## Read first

- [🟡 128 SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md "SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4")

## Read next (later posts that cite this one)

- [🟡 254 Testing race conditions with memory access tracing and stack-based delay injection](../../posts/2026/254-2026-09-maccconc-race-condition.md "Testing race conditions with memory access tracing and stack-based delay injection")

<details><summary>Sections of the original post</summary>

- Choosing Networking
- Booting Up
- Dynamic Memory Allocation
- Accessing User Memory
- Synchronization and Threads
- Randomness
- Authentication
- Packet Delivery

</details>

## External references cited

**Talk / slides / video**

- [in the bind syscall (YouTube)](https://youtu.be/8cOx7vfszZU?t=366)

**Blog post / write-up**

- [The mbuf API is the stuff of nightmares](https://securitylab.github.com/research/apple-xnu-icmp-error-CVE-2018-4407)
- [Pulling jpegs out of thin air](https://lcamtuf.blogspot.com/2014/11/pulling-jpegs-out-of-thin-air.html)
- [Return of the ios sandbox escape lightspeeds back in the race](https://www.synacktiv.com/en/publications/return-of-the-ios-sandbox-escape-lightspeeds-back-in-the-race.html)
- [Apple reopens security flaw ios iphone](https://www.theguardian.com/technology/2019/aug/20/apple-reopens-security-flaw-ios-iphone)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.md) · [Next post →](../../posts/2021/181-2021-05-fuzzing-ios-code-on-macos-at-native.md)
