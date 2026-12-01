# 211 · MTE As Implemented, Part 1: Implementation Testing

🇧🇷 [Leia em português](211-2023-08-mte-as-implemented-part-1.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-08-02 |
| **Author** | Mark Brand |
| **Reading time** | ~15 min (3396 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android), [Hardware / CPU](../../TOPICS.md#platforms-hardware) |
| **Components** | [CPU microarchitecture](../../TOPICS.md#components-cpu), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Side channel / hardware bug](../../TOPICS.md#bug_classes-side-channel), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Memory tagging (MTE)](../../TOPICS.md#techniques-mte), [Speculative execution](../../TOPICS.md#techniques-speculative-execution), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `arm`, `memory-tagging`, `sync-async`, `mte-as-implemented` |
| **Series** | [MTE As Implemented](../../README.md#series-mte-as-implemented) — part 1 of 5 · [next part](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md) → |
| **Original post** | https://projectzero.google/2023/08/mte-as-implemented-part-1.html |

## Summary

Mark Brand tests ARM's Memory Tagging Extension on pre-production hardware: MTE does not block Spectre, tag checks can leak through a side channel, and there are software issues (syscalls, signal handlers, a generic bypass in multi-threaded ASYNC mode).

## Study checklist

- [ ] How MTE works (4-bit tags, SYNC vs. ASYNC)
- [ ] MTE and speculative execution
- [ ] Unchecked syscall arguments
- [ ] Signal handlers and bypasses in multi-threaded settings

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [SafeSide (Google)](https://github.com/google/safeside) — Small, runnable demonstrations of Spectre-style speculative execution leaks. <sub>lab · intermediate</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — The original Meltdown and Spectre papers, FAQ and links to PoCs. <sub>reading · advanced</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 212 MTE As Implemented, Part 2: Mitigation Case Studies](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md "MTE As Implemented, Part 2: Mitigation Case Studies")
- [🔴 213 MTE As Implemented, Part 3: The Kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md "MTE As Implemented, Part 3: The Kernel")
- [🟢 214 Summary: MTE As Implemented](../../posts/2023/214-2023-08-summary-mte-as-implemented.md "Summary: MTE As Implemented")

<details><summary>Sections of the original post</summary>

- Background
- Terminology
- Hardware Implementation
- 1. Does MTE block Spectre? (NO)
- 2. Does tag-check success/failure have a measurable impact on the speculation window length? (Probably NOT)
- Software Implementation
- 1. Handling of system call arguments [ASYNC]
- 2. Handling of system call arguments [SYNC]
- 3. New dangers in signal handlers [ASYNC].
- 4. Generic bypass in multi-threaded environments [ASYNC].
- How wide are these windows?
- [1] It is known/expected that Spectre-type attacks are possible to leak pointer values from memory.
- [2] ARM indicated that this should not be the case (this potential weakness was raised with them early in the MTE design process).
- [3] This assumes that the attacker can't construct a side-channel allowing them to determine when a timer interrupt has happened in the target process, which seems like a reasonable assumption in a remote media-parsing scenario, but less so in the context of a local privilege elevation.
- [4] 95% is a rough estimate - part 2 discusses the reasoning here in more detail; but note that we would consider this a rough reference point for what attackers will likely work towards, and not a hard limit.

</details>

## External references cited

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/210-2023-04-technical-report-into-intel-tdx.md) · [Next post →](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md)
