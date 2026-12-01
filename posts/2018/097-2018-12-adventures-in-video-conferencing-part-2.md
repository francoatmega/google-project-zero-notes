# 097 · Adventures in Video Conferencing Part 2: Fun with FaceTime

🇧🇷 [Leia em português](097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-05 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~9 min (1967 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios), [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `facetime`, `call-replay`, `video-conferencing` |
| **CVEs** | [CVE-2018-4366](https://www.cve.org/CVERecord?id=CVE-2018-4366), [CVE-2018-4367](https://www.cve.org/CVERecord?id=CVE-2018-4367), [CVE-2018-4384](https://www.cve.org/CVERecord?id=CVE-2018-4384) |
| **Series** | [Adventures in Video Conferencing](../../README.md#series-video-conferencing) — part 2 of 5 · ← [previous part](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.md) · [next part](../../posts/2018/098-2018-12-adventures-in-video-conferencing-part-3.md) → |
| **Original post** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-2.html |

## Summary

Fuzzing FaceTime (closed source) by replaying modified calls, finding remote bugs.

## Study checklist

- [ ] Fuzzing closed-source binaries via hooks
- [ ] Call replay

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

## Read first

- [🟢 096 Adventures in Video Conferencing Part 1: The Wild World of WebRTC](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.md "Adventures in Video Conferencing Part 1: The Wild World of WebRTC")

<details><summary>Sections of the original post</summary>

- Fuzzing Set-up
- Call Replay
- Results

</details>

## External references cited

**Talk / slides / video**

- [D2 Decoding an iOS Vulnerability Adam Donenfeld](https://gsec.hitb.org/materials/sg2018/D2%20-%20Decoding%20an%20iOS%20Vulnerability%20-%20Adam%20Donenfeld.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.md) · [Next post →](../../posts/2018/098-2018-12-adventures-in-video-conferencing-part-3.md)
