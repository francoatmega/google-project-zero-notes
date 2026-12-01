# 199 · The curious tale of a fake Carrier.app

🇧🇷 [Leia em português](199-2022-06-curious-case-carrier-app.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-06-23 |
| **Author** | Ian Beer |
| **Reading time** | ~20 min (4608 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Firmware, TEE & baseband](../../TOPICS.md#components-firmware) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `dcp`, `display-coprocessor`, `carrier-app`, `malware` |
| **CVEs** | [CVE-2021-30983](https://www.cve.org/CVERecord?id=CVE-2021-30983) |
| **Original post** | https://projectzero.google/2022/06/curious-case-carrier-app.html |

## Summary

A fake carrier app distributed outside the App Store exploited a bug in the iOS DCP (display coprocessor) driver.

## Study checklist

- [ ] Distribution via enterprise/carrier
- [ ] Display Co-Processor
- [ ] Driver exploitation

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) — C-based firmware patching framework for Broadcom Wi-Fi chips — hands-on with the firmware attacked in Over The Air. <sub>tool · advanced</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🔴 079 Over The Air - Vol. 2, Pt. 3: Exploiting The Wi-Fi Stack on Apple Devices](../../posts/2017/079-2017-10-over-air-vol-2-pt-3-exploiting-wi-fi.md "Over The Air - Vol. 2, Pt. 3: Exploiting The Wi-Fi Stack on Apple Devices")
- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")

## Read next (later posts that cite this one)

- [🟢 200 2022 0-day In-the-Wild Exploitation…so far](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far")
- [🔴 204 A Very Powerful Clipboard: Analysis of a Samsung in-the-wild exploit chain](../../posts/2022/204-2022-11-a-very-powerful-clipboard-samsung-in-the-wild-exploit-chain.md "A Very Powerful Clipboard: Analysis of a Samsung in-the-wild exploit chain")
- [🔴 213 MTE As Implemented, Part 3: The Kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.md "MTE As Implemented, Part 3: The Kernel")

<details><summary>Sections of the original post</summary>

- App structure
- Something's missing? Or am I missing something?
- DCP?
- Setting the stage
- My kingdom for a .dSYM!
- Day 1; Instruction 1
- Object structure
- Exploit flow
- Exploit flow: the other side
- Memory Mapping
- SetBlock_Impl
- sudo make me a DART mapping
- Conclusions

</details>

## External references cited

**Paper / PDF**

- [SP20608 Apple M1 System on Chip Sample](https://www.systemplus.fr/wp-content/uploads/2020/12/SP20608-Apple-M1-System-on-Chip-Sample.pdf)

**Blog post / write-up**

- [TAG has published an additional post with more details around the targeting and the actor](https://blog.google/threat-analysis-group/italian-spyware-vendor-targets-users-in-italy-and-kazakhstan/)
- [Progress report august 2021](https://asahilinux.org/2021/08/progress-report-august-2021/)
- [September 2021](https://asahilinux.org/2021/10/progress-report-september-2021/)
- [Tech Insights](https://www.techinsights.com/blog/two-new-apple-socs-two-market-events-apple-a14-and-m1)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/198-2022-06-an-autopsy-on-zombie-in-wild-0-day.md) · [Next post →](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md)
