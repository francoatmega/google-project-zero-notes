# 037 · Stagefrightened?

🇧🇷 [Leia em português](037-2015-09-stagefrightened.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-09-16 |
| **Author** | Mark Brand |
| **Reading time** | ~19 min (4398 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass), [ROP / JOP](../../TOPICS.md#techniques-rop) |
| **Keywords** | `stagefright`, `libstagefright`, `mp4`, `mediaserver`, `incomplete-patch` |
| **CVEs** | [CVE-2015-3864](https://www.cve.org/CVERecord?id=CVE-2015-3864) |
| **Original post** | https://projectzero.google/2015/09/stagefrightened.html |

## Summary

Mark Brand demonstrates an exploit for CVE-2015-3864 (an incomplete patch of a Stagefright bug) working on Android 5+ (Nexus 5), discussing remote exploitability with ASLR.

## Study checklist

- [ ] MP4 parsing in libstagefright
- [ ] Heap overflow in mediaserver
- [ ] ASLR on Android and brute force
- [ ] Incomplete patches

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 056 Return to libstagefright: exploiting libutils on Android](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.md "Return to libstagefright: exploiting libutils on Android")

## External references cited

**Blog post / write-up**

- [Exodus Intel](https://blog.exodusintel.com/2015/08/13/stagefright-mission-accomplished/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.md) · [Next post →](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.md)
