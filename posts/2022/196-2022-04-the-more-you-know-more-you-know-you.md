# 196 · The More You Know, The More You Know You Don’t Know

🇧🇷 [Leia em português](196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-04-19 |
| **Author** | Maddie Stone |
| **Reading time** | ~26 min (5925 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `0day-itw`, `year-in-review`, `2021` |
| **CVEs** | [CVE-2021-21166](https://www.cve.org/CVERecord?id=CVE-2021-21166), [CVE-2021-26411](https://www.cve.org/CVERecord?id=CVE-2021-26411), [CVE-2021-30632](https://www.cve.org/CVERecord?id=CVE-2021-30632), [CVE-2021-30860](https://www.cve.org/CVERecord?id=CVE-2021-30860), [CVE-2021-30869](https://www.cve.org/CVERecord?id=CVE-2021-30869), [CVE-2021-33742](https://www.cve.org/CVERecord?id=CVE-2021-33742), [CVE-2021-40444](https://www.cve.org/CVERecord?id=CVE-2021-40444), [CVE-2021-42321](https://www.cve.org/CVERecord?id=CVE-2021-42321) |
| **Series** | [In-the-wild 0-day year in review](../../README.md#series-itw-year-review) — part 3 of 4 · ← [previous part](../../posts/2021/176-2021-02-deja-vu-lnerability.md) · [next part](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md) → |
| **Original post** | https://projectzero.google/2022/04/the-more-you-know-more-you-know-you.html |

## Summary

2021 was a record year for detected ITW 0-days (58); more detection and disclosure, but old techniques and similar bugs.

## Study checklist

- [ ] 2021 trends
- [ ] Repeated bug classes
- [ ] By platform

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Data and root cause analyses of 0-days exploited in the wild.

## Read first

- [🔴 104 voucher_swap: Exploiting MIG reference counting in iOS 12](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.md "voucher_swap: Exploiting MIG reference counting in iOS 12")
- [🔴 122 In-the-wild iOS Exploit Chain 5](../../posts/2019/122-2019-08-in-wild-ios-exploit-chain-5.md "In-the-wild iOS Exploit Chain 5")
- [🟢 148 Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.md "Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019")
- [🔴 160 Attacking the Qualcomm Adreno GPU](../../posts/2020/160-2020-09-attacking-qualcomm-adreno-gpu.md "Attacking the Qualcomm Adreno GPU")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.md "Déjà vu-lnerability")
- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")
- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")

## Read next (later posts that cite this one)

- [🟢 200 2022 0-day In-the-Wild Exploitation…so far](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far")

<details><summary>Sections of the original post</summary>

- Executive Summary
- A Record Year for In-the-Wild 0-days
- More detection
- More disclosure
- New Year, Old Techniques
- Chromium (Chrome)
- WebKit (Safari)
- Internet Explorer
- Windows
- iOS/macOS
- Android
- Microsoft Exchange Server
- Outstanding Questions
- Where are the [x] 0-days?
- Do some vendors have no known in-the-wild 0-days because they’ve never been found or because they don’t publicly disclose?
- Are we seeing the same bug patterns because that’s what we know how to detect?
- Where are the spl0itz?
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)

**Talk / slides / video**

- [CVE-2016-4654](https://www.blackhat.com/docs/us-16/materials/us-16-Wang-Pangu-9-Internals.pdf)
- [Presented on this vulnerability at zer0con 2021](https://github.com/wangtielei/Slides/blob/main/zer0con21.pdf)

**Blog post / write-up**

- [About the pegasus project](https://forbiddenstories.org/about-the-pegasus-project/)
- [Hooking candiru another mercenary spyware vendor comes into focus](https://citizenlab.ca/2021/07/hooking-candiru-another-mercenary-spyware-vendor-comes-into-focus/)
- [Devices of palestinian human rights defenders hacked with nso groups pegasus spyware 2](https://www.amnesty.org/en/latest/research/2021/11/devices-of-palestinian-human-rights-defenders-hacked-with-nso-groups-pegasus-spyware-2/)
- [CVE-2021-30869](https://blog.google/threat-analysis-group/analyzing-watering-hole-campaign-using-macos-exploits/)
- [One day short of a fullchain android](https://securitylab.github.com/research/one_day_short_of_a_fullchain_android/)
- [Hafnium targeting exchange servers](https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/)
- [Unpatched microsoft exchange servers vulnerable cve 2020 0688](https://www.cisa.gov/uscert/ncas/current-activity/2020/03/10/unpatched-microsoft-exchange-servers-vulnerable-cve-2020-0688)
- [Breaking news new york times journalist ben hubbard pegasus](https://citizenlab.ca/2021/10/breaking-news-new-york-times-journalist-ben-hubbard-pegasus/)
- [Over](https://www.amnesty.org/en/documents/doc10/4491/2021/en/)
- [Pegasus the new global weapon for silencing journalists](https://forbiddenstories.org/pegasus-the-new-global-weapon-for-silencing-journalists/)
- [Exclusive us state department phones hacked with israeli company spyware sources 2021 12 03](https://www.reuters.com/technology/exclusive-us-state-department-phones-hacked-with-israeli-company-spyware-sources-2021-12-03/)
- [Update campaign targeting security researchers](https://blog.google/threat-analysis-group/update-campaign-targeting-security-researchers/)

**Project Zero RCA / material**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2021-30632](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-30632.html)
- [CVE-2021-37975](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-37975.html)
- [CVE-2021-21166](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-21166.html)
- [CVE-2021-38000](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-38000.html)
- [CVE-2019-13720](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2019/CVE-2019-13720.html)
- [CVE-2020-16009](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-16009.html)
- [CVE-2021-30858](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-30858.html)
- [CVE-2021-1879](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1879.html)
- [CVE-2021-26411](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-26411.html)
- [CVE-2021-33742](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2021/CVE-2021-33742.html)
- [CVE-2021-33742](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-33742.html)
- [CVE-2021-1732](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1732.html)
- [CVE-2022-21882](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-21882.html)
- [CVE-2020-27932](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-27932.html)
- [CVE-2020-27950](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-27950.html)
- [CVE-2019-2215](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2019/CVE-2019-2215.html)
- [CVE-2021-1905](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2021/CVE-2021-1905.html)
- [CVE-2021-1048](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1048.html)
- [CVE-2021-26855](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-26855.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/195-2022-04-cve-2021-1782-ios-in-wild-vulnerability.md) · [Next post →](../../posts/2022/197-2022-05-release-of-technical-report-into-amd.md)
