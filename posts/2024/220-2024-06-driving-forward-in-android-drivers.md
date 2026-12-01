# 220 · Driving forward in Android drivers

🇧🇷 [Leia em português](220-2024-06-driving-forward-in-android-drivers.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-06-13 |
| **Author** | Seth Jenkins |
| **Reading time** | ~22 min (5130 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `mediatek`, `drivers`, `selinux`, `jpeg-accelerator`, `ged` |
| **CVEs** | [CVE-2023-32832](https://www.cve.org/CVERecord?id=CVE-2023-32832), [CVE-2023-32837](https://www.cve.org/CVERecord?id=CVE-2023-32837) |
| **Original post** | https://projectzero.google/2024/06/driving-forward-in-android-drivers.html |

## Summary

Seth Jenkins enumerates drivers reachable by apps on Android devices (MediaTek), finds bugs (JPEG accelerator, GED) and shows exploitation techniques up to root.

## Study checklist

- [ ] Enumerating reachable drivers (SELinux)
- [ ] Bugs in vendor drivers
- [ ] Arbitrary R/W and root

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 215 Analyzing a Modern In-the-wild Android Exploit](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md "Analyzing a Modern In-the-wild Android Exploit")

## Read next (later posts that cite this one)

- [🔴 228 The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md "The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit")
- [🔴 246 A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave](../../posts/2026/246-2026-01-pixel-0-click-part-2.md "A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave")
- [🟢 247 A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?](../../posts/2026/247-2026-01-pixel-0-click-part-3.md "A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?")

<details><summary>Sections of the original post</summary>

- Introduction
- Driver Enumeration: Not as Easy as it Looks
- MediaTek JPEG Decoding Accelerator
- The Journey to root
- Some Other Novel Exploitation Technique
- The GED driver
- Achieving arbitrary read
- Achieving arbitrary write
- Getting a root shell
- Conclusion
- Resources

</details>

## External references cited

**Paper / PDF**

- [Year in Review of ZeroDays](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Year_in_Review_of_ZeroDays.pdf)

**Talk / slides / video**

- [Shmoocon2024 SethJenkins Driving Forward in Android Drivers.mp4](https://archive.org/details/shmoocon2024/Shmoocon2024-SethJenkins-Driving_Forward_in_Android_Drivers.mp4)

**Blog post / write-up**

- [C compilers often throw away writes to objects that are about to be freed](https://www.cryptologie.net/article/419/zeroing-memory-compiler-optimizations-and-memset_s/)

**Project Zero RCA / material**

- [CVE 2022 22265](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-22265.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md) · [Next post →](../../posts/2024/221-2024-06-project-naptime.md)
