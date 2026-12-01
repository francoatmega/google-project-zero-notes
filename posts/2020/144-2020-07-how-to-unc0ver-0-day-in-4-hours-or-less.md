# 144 · How to unc0ver a 0-day in 4 hours or less

🇧🇷 [Leia em português](144-2020-07-how-to-unc0ver-0-day-in-4-hours-or-less.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-07-09 |
| **Author** | Brandon Azad |
| **Reading time** | ~10 min (2234 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Double free](../../TOPICS.md#bug_classes-double-free) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering), [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `unc0ver`, `jailbreak`, `regression` |
| **Original post** | https://projectzero.google/2020/07/how-to-unc0ver-0-day-in-4-hours-or-less.html |

## Summary

Brandon Azad identifies the 0-day used by the unc0ver jailbreak (iOS 13.5) within 4 hours despite obfuscation, with a PoC and the patch history (a regression).

## Study checklist

- [ ] Rapid 0-day analysis
- [ ] Behavioural diffing
- [ ] Patch regressions

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")

<details><summary>Sections of the original post</summary>

- Initial identification
- Confirmation and POC
- Patch history
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [LightSpeed, a race for an iOS/macOS sandbox escape](https://www.synacktiv.com/posts/exploit/lightspeed-a-race-for-an-iosmacos-sandbox-escape.html)
- [Return of the ios sandbox escape lightspeeds back in the race](https://www.synacktiv.com/posts/exploit/return-of-the-ios-sandbox-escape-lightspeeds-back-in-the-race.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/143-2020-06-ff-sandbox-escape-cve-2020-12388.md) · [Next post →](../../posts/2020/145-2020-07-mms-exploit-part-1-introduction-to-qmage.md)
