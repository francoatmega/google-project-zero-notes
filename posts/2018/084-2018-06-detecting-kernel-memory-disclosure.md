# 084 · Detecting Kernel Memory Disclosure – Whitepaper

🇧🇷 [Leia em português](084-2018-06-detecting-kernel-memory-disclosure.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-06-21 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~1 min (288 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows), [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory), [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `bochspwn-reloaded`, `taint-tracking`, `whitepaper` |
| **Original post** | https://projectzero.google/2018/06/detecting-kernel-memory-disclosure.html |

## Summary

Announcement of the Bochspwn Reloaded whitepaper: instrumentation in Bochs that detects uninitialized kernel memory leaks; 70+ bugs in Windows and 10+ in Linux.

## Study checklist

- [ ] Taint tracking of uninitialized memory
- [ ] Dynamic instrumentation in an emulator
- [ ] Kernel-to-user leaks

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [syzkaller](https://github.com/google/syzkaller) — Google's coverage-guided kernel fuzzer; its dashboard (syzbot) is a free source of real kernel bugs to analyse. <sub>tool · advanced</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/bochspwn-reloaded](https://github.com/googleprojectzero/bochspwn-reloaded) — Bochs instrumentation that detects kernel memory disclosure (archived).

## Read next (later posts that cite this one)

- [🟡 235 The Windows Registry Adventure #7: Attack surface analysis](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md "The Windows Registry Adventure #7: Attack surface analysis")

## External references cited

**Paper / PDF**

- [Detecting Kernel Memory Disclosure with x86 Emulation and Taint Tracking](http://j00ru.vexillium.org/papers/2018/bochspwn_reloaded.pdf)

**Talk / slides / video**

- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)
- [Black Hat USA](http://j00ru.vexillium.org/slides/2017/bhusa.pdf)
- [INFILTRATE](http://j00ru.vexillium.org/slides/2018/infiltrate.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/083-2018-05-bypassing-mitigations-by-attacking-jit.md) · [Next post →](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.md)
