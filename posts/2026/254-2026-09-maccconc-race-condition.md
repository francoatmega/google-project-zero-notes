# 254 · Testing race conditions with memory access tracing and stack-based delay injection

🇧🇷 [Leia em português](254-2026-09-maccconc-race-condition.pt-BR.md)

| | |
|---|---|
| **Date** | 2026-09-08 |
| **Author** | Jann Horn |
| **Reading time** | ~16 min (3626 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `delay-injection`, `asan`, `tsan`, `kcov`, `regression-tests` |
| **Original post** | https://projectzero.google/2026/09/maccconc-race-condition.html |

## Summary

Jann Horn proposes a technique to confirm/test races: tracing memory accesses (ASAN/TSAN/KCOV) and injecting stack-based delays to force execution orders.

## Study checklist

- [ ] Memory access instrumentation
- [ ] Delay injection
- [ ] Regression tests for races

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [pwnable.kr](http://pwnable.kr/) — Always-on wargame with pwn challenges from toddler's bottle to hacker's secret. <sub>CTF / wargame · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/MAccConc](https://github.com/googleprojectzero/MAccConc) — Memory access tracing and delay injection to test race conditions.

## Read first

- [🟡 180 Designing sockfuzzer, a network syscall fuzzer for XNU](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.md "Designing sockfuzzer, a network syscall fuzzer for XNU")

<details><summary>Sections of the original post</summary>

- Summary
- Prior work
- Discovering memory accesses that could contribute to race conditions (communication points)
- Implementation detail: ASAN and TSAN
- Implementation detail: KCOV and background work
- Stable identifiers for memory accesses across runs: count-augmented stack traces
- Forcing execution orderings with delay injection
- Constraint-style delay injection (A-happens-before-B)
- Fully specified ordering (context-switch-style)
- Demo: automatic testing
- Demo: GUI
- Implementation status
- Future work
- Use fully specified orderings instead of constraint-style for manual tooling
- Type information for human-readable memory access traces
- Higher-level memory access feedback
- Detecting impossible orderings faster: Deadlock detection
- Fuzzing: Building up test cases with potential communication points like Snowboard
- KCOV output to host-shared memory

</details>

## External references cited

**Paper / PDF**

- [Snowboard](https://dl.acm.org/doi/10.1145/3477132.3483549)

**Talk / slides / video**

- [Catch me if you can](https://github.com/googleprojectzero/SockFuzzer/blob/main/third_party/concurrence/presentations/catch_me_if_you_can.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=OpQvXGJcH4s)
- [SKI](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/fonseca)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2026/253-2026-05-pixel-10-exploit.md) · [Next post →](../../posts/2026/255-2026-09-windows-dangling-com.md)
