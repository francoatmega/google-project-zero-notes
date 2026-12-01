# 067 · Notes on Windows Uniscribe Fuzzing

🇧🇷 [Leia em português](067-2017-04-notes-on-windows-uniscribe-fuzzing.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-04-10 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~12 min (2681 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Fonts](../../TOPICS.md#components-fonts) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `uniscribe`, `text-shaping`, `pageheap` |
| **CVEs** | [CVE-2016-7274](https://www.cve.org/CVERecord?id=CVE-2016-7274), [CVE-2017-0084](https://www.cve.org/CVERecord?id=CVE-2017-0084), [CVE-2017-0086](https://www.cve.org/CVERecord?id=CVE-2017-0086), [CVE-2017-0087](https://www.cve.org/CVERecord?id=CVE-2017-0087), [CVE-2017-0088](https://www.cve.org/CVERecord?id=CVE-2017-0088), [CVE-2017-0089](https://www.cve.org/CVERecord?id=CVE-2017-0089), [CVE-2017-0090](https://www.cve.org/CVERecord?id=CVE-2017-0090), [CVE-2017-0108](https://www.cve.org/CVERecord?id=CVE-2017-0108) |
| **Original post** | https://projectzero.google/2017/04/notes-on-windows-uniscribe-fuzzing.html |

## Summary

29 bugs in Uniscribe font code; the key was the fuzzing approach: corpus, mutation configuration and user-mode crash detection.

## Study checklist

- [ ] Uniscribe and text shaping
- [ ] Corpus, mutation and crash detection (PageHeap)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")
- [🟡 036 Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.md "Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure")
- [🟢 052 A year of Windows kernel font fuzzing #1: the results](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md "A year of Windows kernel font fuzzing #1: the results")
- [🟡 054 A year of Windows kernel font fuzzing #2: the techniques](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md "A year of Windows kernel font fuzzing #2: the techniques")

<details><summary>Sections of the original post</summary>

- Introduction
- Results at a glance
- Input corpus, mutation configuration and adjusting the test harness
- Crash detection
- Conclusions
- References

</details>

## External references cited

**Blog post / write-up**

- [Microsoft windows loaduvstable heap based buffer overflow vulnerability](http://blogs.flexerasoftware.com/secunia-research/2016/12/microsoft_windows_loaduvstable_heap_based_buffer_overflow_vulnerability.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/066-2017-04-pandavirtualization-exploiting-xen.md) · [Next post →](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.md)
