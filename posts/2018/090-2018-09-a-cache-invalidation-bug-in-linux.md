# 090 · A cache invalidation bug in Linux memory management

🇧🇷 [Leia em português](090-2018-09-a-cache-invalidation-bug-in-linux.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-09-26 |
| **Author** | Jann Horn |
| **Reading time** | ~18 min (4028 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass) |
| **Keywords** | `vmacache`, `vma`, `mm`, `dmesg`, `jop` |
| **CVEs** | [CVE-2018-17182](https://www.cve.org/CVERecord?id=CVE-2018-17182) |
| **Original post** | https://projectzero.google/2018/09/a-cache-invalidation-bug-in-linux.html |

## Summary

Exploitation of CVE-2018-17182 (vmacache sequence number overflow) causing a UAF on VMAs, with a leak via dmesg and JOP.

## Study checklist

- [ ] vmacache and sequence numbers
- [ ] VMA use-after-free
- [ ] Leaks via dmesg/WARN
- [ ] Kernel JOP

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) — Classic blog series solving a kernel CTF challenge while adding one mitigation at a time (SMEP, SMAP, KPTI, KASLR). <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")

<details><summary>Sections of the original post</summary>

- The bug
- Reachability and Impact
- BUG_ON(), WARN_ON_ONCE(), and dmesg
- The exploit: Incrementing the sequence number
- The exploit: Replacing the VMA
- The exploit: Leaking pointers from dmesg
- The exploit: JOP (the boring part)
- Fix timeline
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [CVE 2018 17182](https://people.canonical.com/~ubuntu-security/cve/2018/CVE-2018-17182.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/089-2018-09-oatmeal-on-universal-cereal-bus.md) · [Next post →](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.md)
