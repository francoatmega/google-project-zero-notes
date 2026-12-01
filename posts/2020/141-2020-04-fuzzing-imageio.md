# 141 · Fuzzing ImageIO

🇧🇷 [Leia em português](141-2020-04-fuzzing-imageio.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-04-28 |
| **Author** | Samuel Groß |
| **Reading time** | ~9 min (2152 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios), [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Media & image parsing](../../TOPICS.md#components-media), [Messaging & video calls](../../TOPICS.md#components-messaging) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Zero-click / remote](../../TOPICS.md#techniques-zero-click) |
| **Keywords** | `imageio`, `openexr`, `image-parsers`, `closed-source-fuzzing` |
| **CVEs** | [CVE-2020-11760](https://www.cve.org/CVERecord?id=CVE-2020-11760), [CVE-2020-11762](https://www.cve.org/CVERecord?id=CVE-2020-11762), [CVE-2020-11763](https://www.cve.org/CVERecord?id=CVE-2020-11763), [CVE-2020-11764](https://www.cve.org/CVERecord?id=CVE-2020-11764), [CVE-2020-3826](https://www.cve.org/CVERecord?id=CVE-2020-3826), [CVE-2020-3827](https://www.cve.org/CVERecord?id=CVE-2020-3827), [CVE-2020-3878](https://www.cve.org/CVERecord?id=CVE-2020-3878), [CVE-2020-3880](https://www.cve.org/CVERecord?id=CVE-2020-3880) |
| **Original post** | https://projectzero.google/2020/04/fuzzing-imageio.html |

## Summary

Fuzzing the image parsers of Apple's ImageIO (reachable zero-click via messengers), with bugs found including in OpenEXR.

## Study checklist

- [ ] ImageIO as a zero-click surface
- [ ] Fuzzing closed-source code
- [ ] OpenEXR

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

## Read first

- [🔴 131 Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.md "Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641")

## Read next (later posts that cite this one)

- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")

<details><summary>Sections of the original post</summary>

- Introduction
- An Introduction to ImageIO.framework
- Fuzzing Closed Source Image Parsers
- OpenEXR
- Recommendations
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Full-speed Fuzzing: Reducing Fuzzing Overhead through Coverage-guided Tracing](https://arxiv.org/abs/1812.11875)
- [19 Kyoto Fuzzing Binaries using Dynamic Instrumentation](https://project.inria.fr/FranceJapanICST/files/2019/04/19-Kyoto-Fuzzing_Binaries_using_Dynamic_Instrumentation.pdf)

**Talk / slides / video**

- [instrumentation (YouTube)](https://youtu.be/fTNzylTMYks)

**Blog post / write-up**

- [Hacking whatsapp gif rce](https://awakened1712.github.io/hacking/hacking-whatsapp-gif-rce/)
- [Cve 2019 11931](https://www.facebook.com/security/advisories/cve-2019-11931)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.md) · [Next post →](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md)
