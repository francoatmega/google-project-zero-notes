# 038 · Kaspersky: Mo Unpackers, Mo Problems.

🇧🇷 [Leia em português](038-2015-09-kaspersky-mo-unpackers-mo-problems.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-09-22 |
| **Author** | the notorious Tavis Ormandy |
| **Reading time** | ~7 min (1508 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Antivirus & security products](../../TOPICS.md#components-antivirus), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `kaspersky`, `unpackers`, `ssl-interception` |
| **Original post** | https://projectzero.google/2015/09/kaspersky-mo-unpackers-mo-problems.html |

## Summary

Tavis applies fuzzing at scale and design review to Kaspersky Antivirus, finding serious flaws in unpackers, the network IDS, SSL interception and file scanning.

## Study checklist

- [ ] Antivirus as a privileged attack surface
- [ ] Fuzzing at scale
- [ ] Unpackers and format parsers
- [ ] Insecure SSL interception

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. <sub>reading · beginner</sub>

## Read first

- [🟡 023 Analysis and Exploitation of an ESET Vulnerability](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.md "Analysis and Exploitation of an ESET Vulnerability")

## Read next (later posts that cite this one)

- [🟡 044 FireEye Exploitation: Project Zero’s Vulnerability of the Beast](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.md "FireEye Exploitation: Project Zero’s Vulnerability of the Beast")
- [🟡 053 How to Compromise the Enterprise Endpoint](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.md "How to Compromise the Enterprise Endpoint")

## External references cited

**Paper / PDF**

- [Sophos](https://lock.cmpxchg8b.com/sophailv2.pdf)

**Blog post / write-up**

- [Fuzzing at scale](http://googleonlinesecurity.blogspot.com/2011/08/fuzzing-at-scale.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/037-2015-09-stagefrightened.md) · [Next post →](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.md)
