# 039 · Revisiting Apple IPC: (1) Distributed Objects

🇧🇷 [Leia em português](039-2015-09-revisiting-apple-ipc-1-distributed.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-09-28 |
| **Author** | Ian Beer |
| **Reading time** | ~9 min (2094 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Privilege escalation](../../TOPICS.md#techniques-privesc) |
| **Keywords** | `distributed-objects`, `objective-c`, `xpc`, `mig` |
| **CVEs** | [CVE-2015-5754](https://www.cve.org/CVERecord?id=CVE-2015-5754), [CVE-2015-5784](https://www.cve.org/CVERecord?id=CVE-2015-5784) |
| **Original post** | https://projectzero.google/2015/09/revisiting-apple-ipc-1-distributed_28.html |

## Summary

Ian Beer revisits OS X/iOS IPC mechanisms, starting with Distributed Objects (Objective-C), showing how remote objects can be abused for code execution in privileged processes.

## Study checklist

- [ ] Apple IPC mechanisms (XPC, MIG, Mach, DO)
- [ ] Distributed Objects and Objective-C proxies
- [ ] Unsafe deserialisation / remote calls

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>

## Read first

- [🟡 032 Attacking ECMAScript Engines with Redefinition](../../posts/2015/032-2015-08-attacking-ecmascript-engines-with.md "Attacking ECMAScript Engines with Redefinition")

## External references cited

**Talk / slides / video**

- [IanBeer JSS Slides](http://thecyberwire.com/events/docs/IanBeer_JSS_Slides.pdf)
- [Jailbreak security summit 2015 ian beer](http://www.thecyberwire.com/events/jailbreak-security-summit-2015-ian-beer.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.md) · [Next post →](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.md)
