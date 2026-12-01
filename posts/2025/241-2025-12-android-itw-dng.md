# 241 · A look at an Android ITW DNG exploit

🇧🇷 [Leia em português](241-2025-12-android-itw-dng.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-12-12 |
| **Author** | Benoît Sevens, Google Threat Intelligence Group |
| **Reading time** | ~35 min (8045 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media), [Messaging & video calls](../../TOPICS.md#components-messaging) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [Zero-click / remote](../../TOPICS.md#techniques-zero-click) |
| **Keywords** | `samsung`, `quram`, `dng`, `tiff`, `scudo`, `landfall` |
| **CVEs** | [CVE-2025-21042](https://www.cve.org/CVERecord?id=CVE-2025-21042) |
| **Original post** | https://projectzero.google/2025/12/android-itw-dng.html |

## Summary

Analysis of an ITW exploit in a DNG file against Samsung's Quram library (LANDFALL spyware): the bug, heap shaping with Scudo and the exploitation flow.

## Study checklist

- [ ] DNG/TIFF format
- [ ] The Quram library
- [ ] The Scudo allocator

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟡 145 MMS Exploit Part 1: Introduction to the Samsung Qmage Codec and Remote Attack Surface](../../posts/2020/145-2020-07-mms-exploit-part-1-introduction-to-qmage.md "MMS Exploit Part 1: Introduction to the Samsung Qmage Codec and Remote Attack Surface")
- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")

<details><summary>Sections of the original post</summary>

- Introduction
- Attack vector
- A curious image
- Some DNG format basics
- Quram
- Analysis setup
- The bug
- Exploit flow
- Heap shaping strategy
- Scudo
- Quram’s heap allocations
- Final heap layout
- The initial corruption
- Extending the primitives
- Crafting a bogus MapTable opcode
- Leaking interesting pointers
- Preparing the payload
- Triggering the JOP chain
- Payload
- Fix
- Mitigations
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Landfall is new commercial grade android spyware](https://unit42.paloaltonetworks.com/landfall-is-new-commercial-grade-android-spyware/)
- [Behind the shield unmasking scudos defenses](https://www.synacktiv.com/en/publications/behind-the-shield-unmasking-scudos-defenses)
- [Reporting transparency](https://googleprojectzero.blogspot.com/p/reporting-transparency.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md) · [Next post →](../../posts/2025/242-2025-12-thinking-outside-the-box.md)
