# 113 · The Fully Remote Attack Surface of the iPhone

🇧🇷 [Leia em português](113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-08-07 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~19 min (4314 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click), [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `imessage`, `nskeyedarchiver`, `sms`, `mms`, `visual-voicemail` |
| **CVEs** | [CVE-2019-8613](https://www.cve.org/CVERecord?id=CVE-2019-8613), [CVE-2019-8624](https://www.cve.org/CVERecord?id=CVE-2019-8624), [CVE-2019-8626](https://www.cve.org/CVERecord?id=CVE-2019-8626), [CVE-2019-8646](https://www.cve.org/CVERecord?id=CVE-2019-8646), [CVE-2019-8647](https://www.cve.org/CVERecord?id=CVE-2019-8647), [CVE-2019-8661](https://www.cve.org/CVERecord?id=CVE-2019-8661), [CVE-2019-8662](https://www.cve.org/CVERecord?id=CVE-2019-8662), [CVE-2019-8663](https://www.cve.org/CVERecord?id=CVE-2019-8663) |
| **Original post** | https://projectzero.google/2019/08/the-fully-remote-attack-surface-of.html |

## Summary

Natalie investigates the iPhone's interaction-less attack surface: SMS, MMS, Visual Voicemail, email and iMessage (NSKeyedArchiver), finding several serious bugs.

## Study checklist

- [ ] Zero-click attack surface
- [ ] iMessage and NSKeyedArchiver deserialisation
- [ ] Visual Voicemail and MMS

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/iOS-messaging-tools](https://github.com/googleprojectzero/iOS-messaging-tools) — Tools for researching the iMessage attack surface (archived).

## Read first

- [🟢 107 Android Messaging: A Few Bugs Short of a Chain](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.md "Android Messaging: A Few Bugs Short of a Chain")

## Read next (later posts that cite this one)

- [🟡 115 The Many Possibilities of CVE-2019-8646](../../posts/2019/115-2019-08-the-many-possibilities-of-cve-2019-8646.md "The Many Possibilities of CVE-2019-8646")
- [🔴 131 Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.md "Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641")
- [🟡 175 A Look at iMessage in iOS 14](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.md "A Look at iMessage in iOS 14")
- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")

<details><summary>Sections of the original post</summary>

- SMS
- MMS
- Visual Voicemail
- Email
- iMessage
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [OMTP VVM Specification v1 3 Final](http://www.omtp.org/OMTP_VVM_Specification_v1_3_Final.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/112-2019-05-trashing-flow-of-data.md) · [Next post →](../../posts/2019/114-2019-08-down-rabbit-hole.md)
