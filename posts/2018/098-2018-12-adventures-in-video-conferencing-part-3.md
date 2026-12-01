# 098 · Adventures in Video Conferencing Part 3: The Even Wilder World of WhatsApp

🇧🇷 [Leia em português](098-2018-12-adventures-in-video-conferencing-part-3.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-11 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~4 min (928 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Android](../../TOPICS.md#platforms-android), [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `whatsapp`, `pjsip`, `rtp`, `video-conferencing` |
| **CVEs** | [CVE-2018-6344](https://www.cve.org/CVERecord?id=CVE-2018-6344) |
| **Series** | [Adventures in Video Conferencing](../../README.md#series-video-conferencing) — part 3 of 5 · ← [previous part](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.md) · [next part](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.md) → |
| **Original post** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-3.html |

## Summary

Fuzzing WhatsApp's RTP (based on PJSIP), with a replay setup and the bugs found.

## Study checklist

- [ ] PJSIP and VoIP stacks
- [ ] Media fuzzing

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

## Read first

- [🟡 097 Adventures in Video Conferencing Part 2: Fun with FaceTime](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.md "Adventures in Video Conferencing Part 2: Fun with FaceTime")

<details><summary>Sections of the original post</summary>

- Fuzzing Set-up
- Replay Set-up
- Results

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.md) · [Next post →](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.md)
