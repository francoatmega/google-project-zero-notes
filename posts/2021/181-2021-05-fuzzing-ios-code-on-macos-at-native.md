# 181 · Fuzzing iOS code on macOS at native speed

🇧🇷 [Leia em português](181-2021-05-fuzzing-ios-code-on-macos-at-native.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-05-20 |
| **Author** | Samuel Groß |
| **Reading time** | ~12 min (2693 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios), [macOS](../../TOPICS.md#platforms-macos) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `m1`, `apple-silicon`, `interposition`, `no-jailbreak` |
| **Original post** | https://projectzero.google/2021/05/fuzzing-ios-code-on-macos-at-native.html |

## Summary

On M1 Macs, iOS binaries can run natively; the post shows how to load and fuzz iOS libraries on macOS (runner/interpose).

## Study checklist

- [ ] Running iOS code on ARM macOS
- [ ] Function interposition
- [ ] Fuzzing without a jailbreak

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. <sub>tool · intermediate</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

<details><summary>Sections of the original post</summary>

- The Goal
- The Kernel
- Userspace
- Fuzzing
- Conclusion
- Attachment 1: runner.c
- Attachment 2: interpose.c

</details>

## External references cited

**Blog post / write-up**

- [Mac app store sandbox escape](https://saagarjha.com/blog/2020/05/20/mac-app-store-sandbox-escape/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.md) · [Next post →](../../posts/2021/182-2021-06-an-epyc-escape-case-study-of-kvm.md)
