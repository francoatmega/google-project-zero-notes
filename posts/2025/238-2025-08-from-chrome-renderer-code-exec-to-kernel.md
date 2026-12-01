# 238 · From Chrome renderer code exec to kernel with MSG_OOB

🇧🇷 [Leia em português](238-2025-08-from-chrome-renderer-code-exec-to-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-08-08 |
| **Author** | Jann Horn |
| **Reading time** | ~36 min (8208 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `msg-oob`, `unix-sockets`, `chrome-renderer`, `per-cpu` |
| **CVEs** | [CVE-2025-38236](https://www.cve.org/CVERecord?id=CVE-2025-38236) |
| **Original post** | https://projectzero.google/2025/08/from-chrome-renderer-code-exec-to-kernel.html |

## Summary

Jann Horn finds CVE-2025-38236 in MSG_OOB on UNIX sockets (Linux 6.9+), reachable from the Chrome sandbox, and writes an exploit from the renderer to the kernel.

## Study checklist

- [ ] MSG_OOB on UNIX stream sockets
- [ ] Read/write primitives
- [ ] Per-cpu state
- [ ] Sandbox attack surface reduction

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 051 Exploiting Recursion in the Linux Kernel](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.md "Exploiting Recursion in the Linux Kernel")
- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")
- [🔴 206 Exploiting CVE-2022-42703 - Bringing back the stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md "Exploiting CVE-2022-42703 - Bringing back the stack attack")

<details><summary>Sections of the original post</summary>

- Introduction
- Backstory: The feature
- Backstory: The bug, and what led to it
- The initial primitive
- My exploit for this issue
- Discarded strategy for using the write primitive: Pointer increment
- Overall strategy
- Dealing with per-cpu state
- Setting up the read primitive - mostly boring spraying
- Properties of the read primitive
- Locating the kernel image
- Using the read primitive to observe allocator state and other things
- Finding a reallocation target: The magic of CONFIG_RANDOMIZE_KSTACK_OFFSET
- Reallocating a SLUB page as a stack page, with arb-read assistance
- Remaining prerequisites for using the write primitive
- Selecting an OOB overwrite target
- Detecting pipe_write() stack depth
- Letting the reads in the increment primitive see the right data
- Slowing down copy_from_iter()
- Page table control
- Takeaway: Chrome sandbox attack surface
- Takeaway: Esoteric kernel features in core interfaces are an issue for browser sandboxes
- Takeaway: probabilistic mitigations against attackers with arbitrary read
- Takeaway: syzkaller fuzzing and complex data structures
- Takeaway: copy_from_user() delays don’t require FUSE or userfaultfd

</details>

## External references cited

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/237-2025-07-reporting-transparency.md) · [Next post →](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.md)
