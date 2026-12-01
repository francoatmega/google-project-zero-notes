# 205 · Mind the Gap

🇧🇷 [Leia em português](205-2022-11-mind-the-gap.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-11-22 |
| **Author** | Ian Beer |
| **Reading time** | ~3 min (687 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Patch gap](../../TOPICS.md#techniques-patch-gap) |
| **Keywords** | `arm-mali`, `supply-chain` |
| **CVEs** | [CVE-2021-39793](https://www.cve.org/CVERecord?id=CVE-2021-39793), [CVE-2022-22706](https://www.cve.org/CVERecord?id=CVE-2022-22706), [CVE-2022-33917](https://www.cve.org/CVERecord?id=CVE-2022-33917), [CVE-2022-36449](https://www.cve.org/CVERecord?id=CVE-2022-36449) |
| **Original post** | https://projectzero.google/2022/11/mind-the-gap.html |

## Summary

GPU bugs (ARM Mali) fixed upstream but not applied on devices, showing that the patch gap also affects vendors.

## Study checklist

- [ ] Patch gap
- [ ] Android supply chain

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟢 179 Policy and Disclosure: 2021 Edition](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.md "Policy and Disclosure: 2021 Edition")
- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")
- [🟢 200 2022 0-day In-the-Wild Exploitation…so far](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far")

<details><summary>Sections of the original post</summary>

- Introduction
- Taking a closer look
- The "Patch gap" is for vendors, too
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [FirstCon22](https://www.first.org/conference/2022/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/204-2022-11-a-very-powerful-clipboard-samsung-in-the-wild-exploit-chain.md) · [Next post →](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md)
