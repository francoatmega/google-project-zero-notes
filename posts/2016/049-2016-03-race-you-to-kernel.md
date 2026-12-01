# 049 · Race you to the kernel!

🇧🇷 [Leia em português](049-2016-03-race-you-to-kernel.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-03-22 |
| **Author** | Ian Beer |
| **Reading time** | ~6 min (1384 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `xnu`, `task-port`, `setuid`, `execve`, `entitlements`, `kextload` |
| **CVEs** | [CVE-2016-1757](https://www.cve.org/CVERecord?id=CVE-2016-1757) |
| **Original post** | https://projectzero.google/2016/03/race-you-to-kernel.html |

## Summary

A race in XNU when executing a setuid binary: the old task port is invalidated too late, allowing memory manipulation of a euid 0 process; extended to obtain any entitlement and load an unsigned kext.

## Study checklist

- [ ] Task ports and process control in XNU
- [ ] Race window in setuid execve
- [ ] Entitlements and code signing
- [ ] Patching kextload

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 058 task_t considered harmful](../../posts/2016/058-2016-10-taskt-considered-harmful.md "task_t considered harmful")

<details><summary>Sections of the original post</summary>

- Task Ports
- execve
- Somethings not right there…
- Building a reliable exploit
- Going further: codesigning and entitlements
- Patching kextload

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.md) · [Next post →](../../posts/2016/050-2016-03-life-after-isolated-heap.md)
