# 165 · An iOS hacker tries Android

🇧🇷 [Leia em português](165-2020-12-an-ios-hacker-tries-android.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-12-21 |
| **Author** | Brandon Azad |
| **Reading time** | ~57 min (13117 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `samsung`, `npu`, `pan`, `cfi`, `ios-vs-android` |
| **CVEs** | [CVE-2017-2370](https://www.cve.org/CVERecord?id=CVE-2017-2370), [CVE-2020-28343](https://www.cve.org/CVERecord?id=CVE-2020-28343), [CVE-2020-3837](https://www.cve.org/CVERecord?id=CVE-2020-3837) |
| **Original post** | https://projectzero.google/2020/12/an-ios-hacker-tries-android.html |

## Summary

Brandon Azad exploits bugs in Samsung's NPU driver (a heap overflow and an out-of-bounds addition), comparing Android and iOS exploitation techniques: heap shaping, stack manipulation and mitigation bypass.

## Study checklist

- [ ] Samsung NPU driver
- [ ] iOS vs. Android exploitation differences
- [ ] Heap shaping in the Linux/Android kernel
- [ ] Bypassing KASLR, PAN, CFI

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🔴 069 Exception-oriented exploitation on iOS](../../posts/2017/069-2017-04-exception-oriented-exploitation-on-ios.md "Exception-oriented exploitation on iOS")
- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")

<details><summary>Sections of the original post</summary>

- The initial vulnerability report
- 🤖 📱 🧠 👓 🐛🐛
- The heap overflow
- The out-of-bounds addition
- "Hey Siri, how do I exploit Android?"
- Thought experiment: an iOS heap overflow
- Thought experiment: an iOS out-of-bounds addition
- Choosing a path
- Heap shaping
- Stack manipulation
- The write path
- Blocking problems
- Revisiting the read
- Revisiting the write
- Total meltdown
- Revisiting the write (again)
- Sizing the overflow
- Controlling the contents
- The ultimate ROP
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [IPC Voucher UaF Remote Jailbreak Stage 2 (EN)](http://blogs.360.cn/post/IPC%20Voucher%20UaF%20Remote%20Jailbreak%20Stage%202%20(EN).html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md) · [Next post →](../../posts/2021/166-2021-01-in-wild-series-android-exploits.md)
