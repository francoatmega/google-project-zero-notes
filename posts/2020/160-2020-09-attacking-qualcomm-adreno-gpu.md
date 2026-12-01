# 160 · Attacking the Qualcomm Adreno GPU

🇧🇷 [Leia em português](160-2020-09-attacking-qualcomm-adreno-gpu.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-09-08 |
| **Author** | Ben Hawkes |
| **Reading time** | ~28 min (6504 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `adreno`, `kgsl`, `qualcomm`, `gpu-shared-memory` |
| **CVEs** | [CVE-2019-10567](https://www.cve.org/CVERecord?id=CVE-2019-10567), [CVE-2020-11179](https://www.cve.org/CVERecord?id=CVE-2020-11179) |
| **Original post** | https://projectzero.google/2020/09/attacking-qualcomm-adreno-gpu.html |

## Summary

The attack surface of the kgsl (Adreno) driver reachable from apps and a bug that allows escaping the sandbox, with an analysis of GPU mechanisms.

## Study checklist

- [ ] GPU drivers on Android
- [ ] GPU/CPU shared memory
- [ ] App sandbox escape

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")
- [🟢 196 The More You Know, The More You Know You Don’t Know](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know")

## External references cited

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)
- [Armv8 a address translation 100940 0100 en](https://static.docs.arm.com/100940/0100/armv8_a_address%20translation_100940_0100_en.pdf)
- [SMMUv3 architecture specification IHI0070B](https://static.docs.arm.com/ihi0070/b/SMMUv3_architecture_specification_IHI0070B.pdf)

**Blog post / write-up**

- [CVE-2019-10567](https://www.qualcomm.com/company/product-security/bulletins/february-2020-bulletin#_cve-2019-10567)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/159-2020-09-jitsploitation-two.md) · [Next post →](../../posts/2020/161-2020-10-announcing-fuzzilli-research-grant.md)
