# 151 · The core of Apple is PPL: Breaking the XNU kernel's kernel

🇧🇷 [Leia em português](151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-07-31 |
| **Author** | Brandon Azad |
| **Reading time** | ~5 min (1232 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `ppl`, `page-protection-layer`, `physical-mapping` |
| **Original post** | https://projectzero.google/2020/07/the-core-of-apple-is-ppl-breaking-xnu.html |

## Summary

Ideas for bypassing the Page Protection Layer using only a physical mapping primitive, plus a bug found in PPL.

## Study checklist

- [ ] Page Protection Layer
- [ ] Privilege above the kernel

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🔴 103 Taking a page from the kernel's book: A TLB issue in mremap()](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.md "Taking a page from the kernel's book: A TLB issue in mremap()")
- [🔴 137 Mitigations are attack surface, too](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.md "Mitigations are attack surface, too")
- [🔴 150 One Byte to rule them all](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md "One Byte to rule them all")

## Read next (later posts that cite this one)

- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")
- [🔴 185 How a simple Linux kernel memory corruption bug can lead to complete system compromise](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md "How a simple Linux kernel memory corruption bug can lead to complete system compromise")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md) · [Next post →](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.md)
