# 050 · Life After the Isolated Heap

🇧🇷 [Leia em português](050-2016-03-life-after-isolated-heap.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-03-28 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~14 min (3267 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory) |
| **Techniques** | [Heap isolation](../../TOPICS.md#techniques-heap-isolation), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `flash`, `isolated-heap` |
| **CVEs** | [CVE-2016-0984](https://www.cve.org/CVERecord?id=CVE-2016-0984), [CVE-2016-0998](https://www.cve.org/CVERecord?id=CVE-2016-0998) |
| **Original post** | https://projectzero.google/2016/03/life-after-isolated-heap.html |

## Summary

Natalie writes an exploit combining two bugs found after Flash's Isolated Heap was introduced, to measure the mitigation's impact on use-after-frees.

## Study checklist

- [ ] Isolated heap / partitioning
- [ ] Exploiting UAF when types are isolated
- [ ] Combining bugs to bypass mitigations

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- The Isolated Heap
- CVE-2016-0998
- CVE-2016-0984
- Putting it all together
- What’s in the buffer
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Smashing the heap with vector Li](https://0b3dcaf9-a-62cb3a1a-s-sites.googlegroups.com/site/zerodayresearch/smashing_the_heap_with_vector_Li.pdf?attachauth=ANoY7cqJuxIdzdr9r2FUBjPwrbRuEiRHkb93MO3MKyOJSXWISkoMK0Swma6ODx4OC1ZqzMxcQDI7MzSVSR9whu6tYH_DKIRxxRYPeuXC1fYVI6fz2VNVHUJnL4MxYX8emXsHaQ8Ec9etfNGff3KtUdw5X-QfZ7QtYs5b0fBFy5Z-MBXrxU9WZlFFXLkoCcrHeU0WVoj-OFNX_p6cqmkQgCLiHc8Wg6RQhnZu8N_9Nrl32jOuxqHfmT3INnoH33FWadmLL5uFMiCx&attredirects=0)

**Blog post / write-up**

- [Heap isolation](https://blogs.adobe.com/security/tag/heap-isolation)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/049-2016-03-race-you-to-kernel.md) · [Next post →](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.md)
