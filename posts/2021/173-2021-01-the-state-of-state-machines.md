# 173 · The State of State Machines

🇧🇷 [Leia em português](173-2021-01-the-state-of-state-machines.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-01-19 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~16 min (3789 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Keywords** | `webrtc`, `signalling`, `state-machines`, `signal`, `duo`, `messenger`, `privacy` |
| **Original post** | https://projectzero.google/2021/01/the-state-of-state-machines.html |

## Summary

State machine bugs in call signalling (Signal, Duo, Messenger, JioChat, Mocha) that allowed transmitting the callee's audio/video without them answering.

## Study checklist

- [ ] Signalling and state machines
- [ ] Logic bugs in WebRTC
- [ ] Privacy impact

## Read first

- [🟢 096 Adventures in Video Conferencing Part 1: The Wild World of WebRTC](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.md "Adventures in Video Conferencing Part 1: The Wild World of WebRTC")
- [🔴 152 Exploiting Android Messengers with WebRTC: Part 1](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.md "Exploiting Android Messengers with WebRTC: Part 1")
- [🟢 155 Exploiting Android Messengers with WebRTC: Part 3](../../posts/2020/155-2020-08-exploiting-android-messengers-part-3.md "Exploiting Android Messengers with WebRTC: Part 3")

<details><summary>Sections of the original post</summary>

- WebRTC and State Machines
- Signal Messenger
- JioChat and Mocha
- Duo
- Facebook Messenger
- Other Applications
- Discussion
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Video engineering](https://engineering.fb.com/2020/12/21/video-engineering/rsys/)
- [Under the hood building and open sourcing fbthrift](https://engineering.fb.com/2014/02/20/open-source/under-the-hood-building-and-open-sourcing-fbthrift/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/172-2021-01-hunting-for-bugs-in-windows-mini-filter.md) · [Next post →](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.md)
