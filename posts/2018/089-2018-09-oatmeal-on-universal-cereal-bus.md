# 089 · OATmeal on the Universal Cereal Bus: Exploiting Android phones over USB

🇧🇷 [Leia em português](089-2018-09-oatmeal-on-universal-cereal-bus.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-09-10 |
| **Author** | Jann Horn |
| **Reading time** | ~19 min (4364 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Filesystem](../../TOPICS.md#components-filesystem), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Full exploit chain](../../TOPICS.md#techniques-exploit-chain), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `usb`, `vold`, `vfat`, `selinux`, `physical-access`, `zygote` |
| **CVEs** | [CVE-2018-9445](https://www.cve.org/CVERecord?id=CVE-2018-9445), [CVE-2018-9488](https://www.cve.org/CVERecord?id=CVE-2018-9488) |
| **Original post** | https://projectzero.google/2018/09/oatmeal-on-universal-cereal-bus.html |

## Summary

Physical attack over USB against a locked Pixel 2: a bug in vold when mounting USB storage (vfat), followed by a zygote, vold, init, kernel chain, while dealing with SELinux.

## Study checklist

- [ ] USB attack surface on locked phones
- [ ] A "chameleonic" USB mass storage device
- [ ] Privilege chain on Android
- [ ] SELinux and contexts

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>

<details><summary>Sections of the original post</summary>

- The attack surface
- The bug (part 1): Determining partition attributes
- The bug (part 2): Mounting the filesystem
- Exploitation: Chameleonic USB mass storage
- Dealing with SELinux: Triggering the bug twice
- Injecting into zygote
- Crashing the system
- From zygote to vold
- From vold to init context
- From init context to the kernel
- Lessons learned

</details>

## External references cited

**Talk / slides / video**

- [Andrzej Pietrasiewicz's talk Make your own USB gadget](https://events.static.linuxfound.org/sites/events/files/slides/LinuxConNA-Make-your-own-USB-gadget-Andrzej.Pietrasiewicz.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/088-2018-08-the-problems-and-promise-of-webassembly.md) · [Next post →](../../posts/2018/090-2018-09-a-cache-invalidation-bug-in-linux.md)
