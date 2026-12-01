# 103 · Taking a page from the kernel's book: A TLB issue in mremap()

🇧🇷 [Leia em português](103-2019-01-taking-page-from-kernels-book-tlb-issue.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-01-17 |
| **Author** | Jann Horn |
| **Reading time** | ~21 min (4762 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Privilege escalation](../../TOPICS.md#techniques-privesc), [Page table attacks](../../TOPICS.md#techniques-page-table) |
| **Keywords** | `tlb`, `mremap`, `mm`, `page-cache`, `dirty-cow` |
| **CVEs** | [CVE-2016-5195](https://www.cve.org/CVERecord?id=CVE-2016-5195), [CVE-2017-15588](https://www.cve.org/CVERecord?id=CVE-2017-15588), [CVE-2018-1038](https://www.cve.org/CVERecord?id=CVE-2018-1038), [CVE-2018-18281](https://www.cve.org/CVERecord?id=CVE-2018-18281) |
| **Original post** | https://projectzero.google/2019/01/taking-page-from-kernels-book-tlb-issue.html |

## Summary

Jann Horn explains late TLB flush bugs in kernels and exploits one in Linux mremap(), which allows access to already freed physical pages, using a page cache strategy.

## Study checklist

- [ ] TLBs and paging-structure caches
- [ ] Memory management bugs (Dirty COW etc.)
- [ ] Page allocator and page reuse
- [ ] Forcing page cache reload and choosing a victim page

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. <sub>CTF / wargame · advanced</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🔴 137 Mitigations are attack surface, too](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.md "Mitigations are attack surface, too")
- [🔴 151 The core of Apple is PPL: Breaking the XNU kernel's kernel](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md "The core of Apple is PPL: Breaking the XNU kernel's kernel")

<details><summary>Sections of the original post</summary>

- Introduction: Bugs in Memory Management code
- Introduction: TLBs and paging-structure caches
- Linux: mremap() TLB flush too late
- The bug
- Locks and preemption
- The page allocator
- Exploit strategy
- Forcing page cache reloads
- Picking a victim page
- Putting it together
- Timeline
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Intel Optimization Reference Manual](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-optimization-manual.pdf)
- [Revanc ir cs 77](https://www.cs.vu.nl/~herbertb/download/papers/revanc_ir-cs-77.pdf)
- [Lcjp13 ishimatsu](https://events.static.linuxfound.org/sites/events/files/lcjp13_ishimatsu.pdf)
- [arxiv.org/abs/1710.00551](https://arxiv.org/abs/1710.00551)

**Talk / slides / video**

- [are coming (YouTube)](https://www.youtube.com/watch?v=BxJm-Ujipcg)

**Blog post / write-up**

- [CVE-2018-1038](http://blog.frizk.net/2018/03/total-meltdown.html)
- [Golang data races to break memory safety](https://blog.stalkr.net/2015/04/golang-data-races-to-break-memory-safety.html)
- [Software Optimization Guides](https://developer.amd.com/resources/developer-guides-manuals/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/102-2018-12-on-vbscript.md) · [Next post →](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.md)
