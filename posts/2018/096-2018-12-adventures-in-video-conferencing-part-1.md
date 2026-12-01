# 096 · Adventures in Video Conferencing Part 1: The Wild World of WebRTC

🇧🇷 [Leia em português](096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-04 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~8 min (1867 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `webrtc`, `rtp`, `rtcp`, `signalling`, `video-conferencing` |
| **CVEs** | [CVE-2018-16071](https://www.cve.org/CVERecord?id=CVE-2018-16071), [CVE-2018-16083](https://www.cve.org/CVERecord?id=CVE-2018-16083), [CVE-2018-6129](https://www.cve.org/CVERecord?id=CVE-2018-6129), [CVE-2018-6130](https://www.cve.org/CVERecord?id=CVE-2018-6130), [CVE-2018-6155](https://www.cve.org/CVERecord?id=CVE-2018-6155), [CVE-2018-6156](https://www.cve.org/CVERecord?id=CVE-2018-6156), [CVE-2018-6157](https://www.cve.org/CVERecord?id=CVE-2018-6157) |
| **Series** | [Adventures in Video Conferencing](../../README.md#series-video-conferencing) — part 1 of 5 · [next part](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.md) → |
| **Original post** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-1.html |

## Summary

Start of the video conferencing attack surface series: architecture, signalling and RTP fuzzing in WebRTC.

## Study checklist

- [ ] Video conferencing architecture
- [ ] Signalling vs. media (RTP/RTCP)
- [ ] RTP fuzzing

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 152 Exploiting Android Messengers with WebRTC: Part 1](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.md "Exploiting Android Messengers with WebRTC: Part 1")
- [🟡 173 The State of State Machines](../../posts/2021/173-2021-01-the-state-of-state-machines.md "The State of State Machines")
- [🟡 190 Zooming in on Zero-click Exploits](../../posts/2022/190-2022-01-zooming-in-on-zero-click-exploits.md "Zooming in on Zero-click Exploits")

<details><summary>Sections of the original post</summary>

- Typical Video Conferencing Architecture
- WebRTC
- WebRTC Signalling
- RTP Fuzzing

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.md) · [Next post →](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.md)
