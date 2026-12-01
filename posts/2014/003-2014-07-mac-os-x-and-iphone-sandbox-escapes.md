# 003 · Mac OS X and iPhone sandbox escapes

🇧🇷 [Leia em português](003-2014-07-mac-os-x-and-iphone-sandbox-escapes.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-07-30 |
| **Author** | Chris Evans |
| **Reading time** | ~2 min (361 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Kernel](../../TOPICS.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `iokit`, `bug-tracker`, `poc` |
| **Original post** | https://projectzero.google/2014/07/mac-os-x-and-iphone-sandbox-escapes.html |

## Summary

Short post explaining Project Zero's process for making bugs public after the patch, using as an example a batch of OS X and iOS sandbox escapes and kernel bugs fixed by Apple. Points to tracker issues with PoCs.

## Study checklist

- [ ] How bugs are published after the patch
- [ ] OS X/iOS sandbox escapes via privileged services
- [ ] Kernel bugs (IOKit) reachable from the sandbox
- [ ] Reading PoCs on the bug tracker as study material

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟢 001 Announcing Project Zero](../../posts/2014/001-2014-07-announcing-project-zero.md "Announcing Project Zero")

## Read next (later posts that cite this one)

- [🟡 012 Finding and exploiting ntpd vulnerabilities](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.md "Finding and exploiting ntpd vulnerabilities")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md) · [Next post →](../../posts/2014/004-2014-08-what-does-pointer-look-like-anyway.md)
