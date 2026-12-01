# 128 · SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4

🇧🇷 [Leia em português](128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-12-10 |
| **Author** | Ned Williamson |
| **Reading time** | ~38 min (8680 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `xnu`, `sockets`, `protobuf`, `tfp0`, `sockpuppet` |
| **CVEs** | [CVE-2019-8605](https://www.cve.org/CVERecord?id=CVE-2019-8605) |
| **Original post** | https://projectzero.google/2019/12/sockpuppet-walkthrough-of-kernel.html |

## Summary

Ned Williamson shows how network fuzzing (protobuf) found a UAF in XNU sockets (CVE-2019-8605) and the process, as an iOS beginner, of turning it into tfp0.

## Study checklist

- [ ] Fuzzing a network stack with protobuf
- [ ] UAF and heap spray in XNU
- [ ] tfp0 and fake structures

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) — XNU network stack fuzzer running in userspace (archived).

## Read first

- [🟡 024 What is a "good" memory corruption vulnerability?](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md "What is a 'good' memory corruption vulnerability?")
- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")
- [🔴 118 In-the-wild iOS Exploit Chain 1](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.md "In-the-wild iOS Exploit Chain 1")
- [🔴 119 In-the-wild iOS Exploit Chain 2](../../posts/2019/119-2019-08-in-wild-ios-exploit-chain-2.md "In-the-wild iOS Exploit Chain 2")

## Read next (later posts that cite this one)

- [🔴 133 Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md "Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution")
- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")
- [🟡 180 Designing sockfuzzer, a network syscall fuzzer for XNU](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.md "Designing sockfuzzer, a network syscall fuzzer for XNU")

<details><summary>Sections of the original post</summary>

- Introduction
- Bug Hunting
- Why network fuzzing?
- From Protobuf to PoC
- Exploitation
- How use after free works
- Bootstrapping better primitives
- Implementing and testing the heap spray
- Learning about tfp0
- Defeating ASLR and faking data structures
- Injecting our kernel_task port
- Evaluating PAC and MTE
- The iOS Exploit Meta
- A bug’s life
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [here (YouTube)](https://www.youtube.com/watch?v=YV3jewkUJ54)
- [Cansecwest 2017 portal to the ios core](https://www.slideshare.net/i0n1c/cansecwest-2017-portal-to-the-ios-core)

**Blog post / write-up**

- [ICMP packet parsing buffer overflow](https://lgtm.com/blog/apple_xnu_icmp_error_CVE-2018-4407)
- [Adopting arm memory tagging extension](https://security.googleblog.com/2019/08/adopting-arm-memory-tagging-extension.html)
- [Enhancing memory safety](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/enhancing-memory-safety)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.md) · [Next post →](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.md)
