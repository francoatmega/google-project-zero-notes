# 100 · Adventures in Video Conferencing Part 5: Where Do We Go from Here?

🇧🇷 [Leia em português](100-2018-12-adventures-in-video-conferencing-part-5.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-13 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~5 min (1064 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `video-conferencing`, `recommendations` |
| **Series** | [Adventures in Video Conferencing](../../README.md#series-video-conferencing) — part 5 of 5 · ← [previous part](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.md) |
| **Original post** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-5.html |

## Summary

Conclusion: 11 bugs in WebRTC, FaceTime and WhatsApp, most found with under 15 minutes of RTP fuzzing; recommendations and tools for developers.

## Study checklist

- [ ] Why video conferencing bugs are shallow
- [ ] Testing tools
- [ ] Recommendations for developers

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

## Read first

- [🟢 099 Adventures in Video Conferencing Part 4: What Didn't Work Out with WhatsApp](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.md "Adventures in Video Conferencing Part 4: What Didn't Work Out with WhatsApp")

<details><summary>Sections of the original post</summary>

- WebRTC Bug Reporting
- Video Conferencing Test Tools
- Video Conferencing Standards
- The Scope of Video Conferencing
- Recommendations for Developers
- Tools
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.md) · [Next post →](../../posts/2018/101-2018-12-searching-statically-linked-vulnerable.md)
