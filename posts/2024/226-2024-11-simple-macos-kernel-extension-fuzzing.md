# 226 · Simple macOS kernel extension fuzzing in userspace with IDA and TinyInst

🇧🇷 [Leia em português](226-2024-11-simple-macos-kernel-extension-fuzzing.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-11-21 |
| **Author** | Ivan Fratric |
| **Reading time** | ~10 min (2405 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `kext`, `appleavd`, `tinyinst`, `ida`, `av1` |
| **Original post** | https://projectzero.google/2024/11/simple-macos-kernel-extension-fuzzing.html |

## Summary

Extracts kext code (AppleAVD) and runs it in userspace with a custom TinyInst module to fuzz AV1 parsing, with bugs found.

## Study checklist

- [ ] Extracting and loading kernel code
- [ ] TinyInst modules
- [ ] Fuzzing video parsing

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Lightweight dynamic instrumentation library used to collect coverage from closed-source code.

<details><summary>Sections of the original post</summary>

- Extracting kernel extension code
- Loading and running
- Writing a custom TinyInst module
- Fuzzing and findings
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [Cinema time!](https://2022.hexacon.fr/slides/hexacon2022_AppleAVD.pdf)
- [KextFuzz](https://www.usenix.org/conference/usenixsecurity23/presentation/yin)

**Blog post / write-up**

- [Fairplay research](https://github.com/pwn0rz/fairplay_research)
- [Pishi](https://r00tkitsmm.github.io/fuzzing/2024/11/08/Pishi.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md) · [Next post →](../../posts/2024/227-2024-12-windows-tooling-updates-oleviewnet.md)
