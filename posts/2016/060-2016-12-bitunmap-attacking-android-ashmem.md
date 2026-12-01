# 060 · BitUnmap: Attacking Android Ashmem

🇧🇷 [Leia em português](060-2016-12-bitunmap-attacking-android-ashmem.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-12-01 |
| **Author** | Gal Beniamini |
| **Reading time** | ~20 min (4657 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [ROP / JOP](../../TOPICS.md#techniques-rop), [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass) |
| **Keywords** | `ashmem`, `shared-memory`, `system-server`, `binder` |
| **CVEs** | [CVE-2016-6707](https://www.cve.org/CVERecord?id=CVE-2016-6707) |
| **Original post** | https://projectzero.google/2016/12/bitunmap-attacking-android-ashmem.html |

## Summary

Gal Beniamini shows how false assumptions about ashmem lead to a bug in system code (system_server), with an exploitation strategy that includes a short ROP chain and shaping the address space to avoid needing an ASLR bypass.

## Study checklist

- [ ] Ashmem and shared memory on Android
- [ ] Leaky abstractions as a bug source
- [ ] Choosing a target service and structure
- [ ] ROP and address space shaping

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 062 Lifting the (Hyper) Visor: Bypassing Samsung’s Real-Time Kernel Protection](../../posts/2017/062-2017-02-lifting-hyper-visor-bypassing-samsungs.md "Lifting the (Hyper) Visor: Bypassing Samsung’s Real-Time Kernel Protection")
- [🔴 068 Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 2)](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.md "Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 2)")
- [🔴 072 Trust Issues: Exploiting TrustZone TEEs](../../posts/2017/072-2017-07-trust-issues-exploiting-trustzone-tees.md "Trust Issues: Exploiting TrustZone TEEs")

<details><summary>Sections of the original post</summary>

- One Device to Bind Them
- Sharing (memory) is Caring
- Mismatching Assumptions
- Thinking of an Exploit Strategy
- Finding a Target Service
- Finding a Target Data Structure
- Hanging by a Thread
- A Short ROP Chain
- Bypassing the need to Bypass ASLR
- Shaping the Address Space
- Putting it All Together
- Afterword
- Timeline

</details>

## External references cited

**Paper / PDF**

- [Binder](https://www.nds.rub.de/media/attachments/files/2012/03/binder.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/059-2016-11-breaking-chain.md) · [Next post →](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.md)
