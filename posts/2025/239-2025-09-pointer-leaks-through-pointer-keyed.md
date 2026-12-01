# 239 · Pointer leaks through pointer-keyed data structures

🇧🇷 [Leia em português](239-2025-09-pointer-leaks-through-pointer-keyed.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-09-26 |
| **Author** | Jann Horn |
| **Reading time** | ~15 min (3430 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios), [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass) |
| **Keywords** | `hash-tables`, `nsdictionary`, `serialisation`, `hashdos`, `pointer-leak` |
| **Original post** | https://projectzero.google/2025/09/pointer-leaks-through-pointer-keyed.html |

## Summary

A technique to leak pointers remotely without memory corruption or timing: the iteration order of pointer-keyed hash tables (NSDictionary, etc.) reveals address bits after serialisation.

## Study checklist

- [ ] hashDoS and hash table ordering
- [ ] Serialisation as a leak channel
- [ ] Singletons (NSNull) and NSNumber

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwnable.tw](https://pwnable.tw/) — Harder always-on wargame focused on heap exploitation and modern glibc. <sub>CTF / wargame · advanced</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")

<details><summary>Sections of the original post</summary>

- Introduction
- Background - the tech tree
- hashDoS
- hashDoS as a timing attack
- Linux: object ordering leak through in-order listing of a pointer-keyed tree
- Serialization attacks
- An artificial test case
- Building blocks
- The NSNull / CFNull singleton
- NSNumber
- NSDictionary
- The attack
- The basic idea: Infoleak through key ordering in serialized NSDictionary
- Extending it: Leaking the entire bucket index
- Some math: Leaking the entire hash_code
- Putting it together
- The reproducer
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Wrote in Phrack issue 53 back in 1998](https://phrack.org/issues/53/13)
- [Woot15 paper peles](https://www.usenix.org/system/files/conference/woot15/woot15-paper-peles.pdf)

**Talk / slides / video**

- [2007 28C3 Effective DoS on web application platforms](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf)
- [28c3 4680 en effective dos attacks against web application platforms](https://media.ccc.de/v/28c3-4680-en-effective_dos_attacks_against_web_application_platforms)
- [Siphashdos 29c3 slides](https://www.aumasson.jp/siphash/siphashdos_29c3_slides.pdf)

**Blog post / write-up**

- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Java Deserialization Cheat Sheet](https://github.com/GrrrDog/Java-Deserialization-Cheat-Sheet)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/238-2025-08-from-chrome-renderer-code-exec-to-kernel.md) · [Next post →](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md)
