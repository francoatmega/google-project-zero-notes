# 188 · This shouldn't have happened: A vulnerability postmortem

🇧🇷 [Leia em português](188-2021-12-this-shouldnt-have-happened.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-12-01 |
| **Author** | Tavis Ormandy |
| **Reading time** | ~8 min (1916 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Libraries, compilers & AI tooling](../../TOPICS.md#components-toolchain) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `nss`, `signature-verification`, `postmortem` |
| **CVEs** | [CVE-2021-43527](https://www.cve.org/CVERecord?id=CVE-2021-43527) |
| **Original post** | https://projectzero.google/2021/12/this-shouldnt-have-happened.html |

## Summary

Tavis finds a trivial overflow in NSS signature verification and analyses why fuzzing and review missed it: arbitrary limits and missing end-to-end tests.

## Study checklist

- [ ] Fuzzing gaps
- [ ] Arbitrary size limits
- [ ] Engineering lessons

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

<details><summary>Sections of the original post</summary>

- Introduction
- Analysis
- How did I find the bug?
- Stack Coverage
- Object Isolation
- Do these approaches work?
- Lessons Learned
- What went wrong
- Issue #1 Missing end-to-end testing.
- Issue #2 Arbitrary size limits.
- Issue #3 Misleading metrics.
- What Worked
- Recommendations
- Short Term
- Solution
- Credits

</details>

## External references cited

**Blog post / write-up**

- [Memory safety](https://research.mozilla.org/rust/)
- [Nss fuzzing corpus](https://github.com/mozilla/nss-fuzzing-corpus)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.md) · [Next post →](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md)
