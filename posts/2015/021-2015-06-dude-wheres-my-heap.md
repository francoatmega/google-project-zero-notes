# 021 · Dude, where’s my heap?

🇧🇷 [Leia em português](021-2015-06-dude-wheres-my-heap.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-06-15 |
| **Author** | Ivan Fratric |
| **Reading time** | ~10 min (2380 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass), [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming) |
| **Keywords** | `internet-explorer`, `heap-spray`, `high-entropy-aslr` |
| **Original post** | https://projectzero.google/2015/06/dude-wheres-my-heap.html |

## Summary

Ivan Fratric shows how to bypass Windows 8 High Entropy Bottom-Up Randomization in 64-bit Internet Explorer and get heap sprays at predictable addresses again.

## Study checklist

- [ ] Heap spraying in browsers
- [ ] High Entropy ASLR on 64-bit Windows
- [ ] Bypass to get predictable addresses
- [ ] Vendor response and bug collision

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- The Issue
- Description of the Exploit
- Reproducing the Issue
- Vendor response
- Potential collision with HP Security Research
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [High Entropy Bottom-Up Randomization](https://media.blackhat.com/bh-us-12/Briefings/M_Miller/BH_US_12_Miller_Exploit_Mitigation_Slides.pdf)

**Blog post / write-up**

- [MemoryProtector](http://blog.fortinet.com/post/is-use-after-free-exploitation-dead-the-new-ie-memory-protector-will-tell-you)
- [Web performance when millisecond resolution just isn t enough](http://blogs.msdn.com/b/ie/archive/2012/10/19/web-performance-when-millisecond-resolution-just-isn-t-enough.aspx)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/020-2015-05-in-console-able.md) · [Next post →](../../posts/2015/022-2015-06-owning-internet-printing-case-study-in.md)
