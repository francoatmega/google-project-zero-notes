# 223 · Effective Fuzzing: A Dav1d Case Study

🇧🇷 [Leia em português](223-2024-10-effective-fuzzing-dav1d-case-study.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-10-03 |
| **Author** | Nick Galloway |
| **Reading time** | ~8 min (1770 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `dav1d`, `av1`, `oss-fuzz`, `fuzzing-space` |
| **CVEs** | [CVE-2024-1580](https://www.cve.org/CVERecord?id=CVE-2024-1580) |
| **Original post** | https://projectzero.google/2024/10/effective-fuzzing-dav1d-case-study.html |

## Summary

An integer overflow in the dav1d AV1 decoder (CVE-2024-1580) that OSS-Fuzz did not find; explains defining the fuzzing space and the modified fuzzer.

## Study checklist

- [ ] Limitations of existing fuzzers
- [ ] Defining the input space
- [ ] Integer overflow to OOB write

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

<details><summary>Sections of the original post</summary>

- Background
- Dav1d
- The integer overflow
- Fuzzing Space Definition
- Modified Dav1d Fuzzer
- Conclusion
- P.S.: OSS-Fuzz Bughunters Reward Program

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md) · [Next post →](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md)
