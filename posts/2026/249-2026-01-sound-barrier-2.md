# 249 · Breaking the Sound Barrier, Part II: Exploiting CVE-2024-54529

🇧🇷 [Leia em português](249-2026-01-sound-barrier-2.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-01-30 |
| **Author** | Dillon Franke, Google Information Security Engineering, 20% time on Project Zero |
| **Reading time** | ~13 min (2887 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Media & image parsing](../../TOPICS.md#components-media), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Type confusion](../../TOPICS.md#bug_classes-type-confusion), [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [ROP / JOP](../../TOPICS.md#techniques-rop), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `coreaudiod`, `corefoundation`, `cfstring`, `plists`, `sound-barrier` |
| **CVEs** | [CVE-2024-54529](https://www.cve.org/CVERecord?id=CVE-2024-54529), [CVE-2025-31235](https://www.cve.org/CVERecord?id=CVE-2025-31235) |
| **Series** | [Breaking the Sound Barrier (CoreAudio)](../../README.md#series-sound-barrier) — part 2 of 2 · ← [previous part](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md) |
| **Original post** | https://projectzero.google/2026/01/sound-barrier-2.html |

## Summary

Exploiting the type confusion in coreaudiod: forcing OOB reads, uninitialized memory and heap feng shui with property lists.

## Study checklist

- [ ] Type confusion in CoreFoundation
- [ ] Heap feng shui with plists
- [ ] Exploitation tooling on macOS

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🟡 234 Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md "Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages")

<details><summary>Sections of the original post</summary>

- The Vulnerability: A Quick Recap
- Understanding the Objective
- Initial Exploitation Attempts and the CFString Hurdle
- Tools of the Trade
- Forcing Out-of-Bounds Reads on the Heap
- A Glimmer of Hope: Uninitialized Memory in the ngne Object
- The Tricky Constraint
- A New Exploitation Strategy
- Heap Feng Shui with Property Lists
- Freeing the Data
- Reusing the Freed Data in an ngne Object
- A New Hope: Startup ngne Objects
- Loading Into Memory on Startup
- Updated Exploitation Strategy
- Validating the Approach
- Building the ROP Chain
- Demo
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/248-2026-01-windows-administrator-protection.md) · [Next post →](../../posts/2026/250-2026-02-windows-administrator-protection.md)
