# 109 · Splitting atoms in XNU

🇧🇷 [Leia em português](109-2019-04-splitting-atoms-in-xnu.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-04-01 |
| **Author** | Ian Beer |
| **Reading time** | ~31 min (7084 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [PAC bypass](../../TOPICS.md#techniques-pac-bypass) |
| **Keywords** | `xnu`, `vm-map-copy`, `double-fetch`, `xpc`, `toctou` |
| **CVEs** | [CVE-2017-2456](https://www.cve.org/CVERecord?id=CVE-2017-2456), [CVE-2019-6213](https://www.cve.org/CVERecord?id=CVE-2019-6213) |
| **Original post** | https://projectzero.google/2019/04/splitting-atoms-in-xnu.html |

## Summary

A locking bug in XNU's virtual memory subsystem creates unexpected shared memory, yielding a TOCTOU that turns into a heap overflow in XPC, used to escape the sandbox; includes a discussion of PAC.

## Study checklist

- [ ] XNU virtual memory and vm_map_copy
- [ ] Double fetch / TOCTOU
- [ ] XPC parsing
- [ ] Userspace PAC primitives

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>

## Read first

- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")

## Read next (later posts that cite this one)

- [🔴 118 In-the-wild iOS Exploit Chain 1](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.md "In-the-wild iOS Exploit Chain 1")
- [🔴 150 One Byte to rule them all](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md "One Byte to rule them all")

<details><summary>Sections of the original post</summary>

- TL;DR
- Part I: A virtual memory bug
- What's in your space?
- Copyin'
- Only mostly atomic...
- Overlap
- build-your-own-bug with virtual memory issues
- Part II: Escaping userspace sandboxes with PAC
- unPACking Pointer Authentication Codes
- PAC primitives
- Necessary compromises...
- Exploiting memory corruption in the presence of PAC
- goto 10
- Gadget Collection
- Stealing sock(et)s
- remote space introspection
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [BeVX 2018 Crashing to root](https://bazad.github.io/presentations/beVX-2018-Crashing-to-root.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.md) · [Next post →](../../posts/2019/110-2019-04-virtually-unlimited-memory-escaping.md)
