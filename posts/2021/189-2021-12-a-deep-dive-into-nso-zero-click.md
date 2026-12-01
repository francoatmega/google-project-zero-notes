# 189 · A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution

🇧🇷 [Leia em português](189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-12-15 |
| **Author** | Ian Beer |
| **Reading time** | ~14 min (3141 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media) |
| **Bug classes** | [Integer overflow / truncation](../../TOPICS.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click), [Weird machines](../../TOPICS.md#techniques-weird-machine) |
| **Keywords** | `forcedentry`, `nso`, `jbig2`, `coregraphics`, `pdf` |
| **CVEs** | [CVE-2021-30860](https://www.cve.org/CVERecord?id=CVE-2021-30860) |
| **Series** | [FORCEDENTRY (NSO iMessage exploit)](../../README.md#series-forcedentry) — part 1 of 2 · [next part](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md) → |
| **Original post** | https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html |

## Summary

Analysis of the FORCEDENTRY exploit: an integer overflow in JBIG2 (CoreGraphics) via a GIF/PDF file, building a virtual computer out of logic gates with JBIG2 operations to execute code.

## Study checklist

- [ ] Image parsing in iMessage
- [ ] JBIG2 and integer overflow
- [ ] Computing with bitmap operations (weird machine)

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read first

- [🟡 141 Fuzzing ImageIO](../../posts/2020/141-2020-04-fuzzing-imageio.md "Fuzzing ImageIO")
- [🟡 175 A Look at iMessage in iOS 14](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.md "A Look at iMessage in iOS 14")

## Read next (later posts that cite this one)

- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")
- [🟢 196 The More You Know, The More You Know You Don’t Know](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know")
- [🔴 232 Blasting Past Webp](../../posts/2025/232-2025-03-blasting-past-webp.md "Blasting Past Webp")
- [🔴 241 A look at an Android ITW DNG exploit](../../posts/2025/241-2025-12-android-itw-dng.md "A look at an Android ITW DNG exploit")

## External references cited

**Blog post / write-up**

- [Countering cyber proliferation zeroing in on access as a service](https://www.atlanticcouncil.org/in-depth-research-reports/report/countering-cyber-proliferation-zeroing-in-on-access-as-a-service/)
- [Surveillance technology at the fair](https://www.atlanticcouncil.org/in-depth-research-reports/issue-brief/surveillance-technology-at-the-fair/)
- [Human rights policy](https://www.nsogroup.com/governance/human-rights-policy/)
- [Stopping the press new york times journalist targeted by saudi linked pegasus spyware operator](https://citizenlab.ca/2020/01/stopping-the-press-new-york-times-journalist-targeted-by-saudi-linked-pegasus-spyware-operator/)
- [Morocco human rights defenders targeted with nso groups spyware](https://www.amnesty.org/en/latest/research/2019/10/morocco-human-rights-defenders-targeted-with-nso-groups-spyware/)
- [Bahrain hacks activists with nso group zero click iphone exploits](https://citizenlab.ca/2021/08/bahrain-hacks-activists-with-nso-group-zero-click-iphone-exploits/)
- [Amnesty international among targets of nso powered campaign](https://www.amnesty.org/en/latest/research/2018/08/amnesty-international-among-targets-of-nso-powered-campaign/)
- [Commerce adds nso group and other foreign companies entity list](https://www.commerce.gov/news/press-releases/2021/11/commerce-adds-nso-group-and-other-foreign-companies-entity-list)
- [Million Dollar Dissident from 2016](https://citizenlab.ca/2016/08/million-dollar-dissident-iphone-zero-day-nso-group-uae/)
- [D. Kriesel's blog has some motivating examples](http://www.dkriesel.com/en/blog/2013/0802_xerox-workcentres_are_switching_written_numbers_when_scanning)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/188-2021-12-this-shouldnt-have-happened.md) · [Next post →](../../posts/2022/190-2022-01-zooming-in-on-zero-click-exploits.md)
