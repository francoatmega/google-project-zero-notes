# 176 · Déjà vu-lnerability

🇧🇷 [Leia em português](176-2021-02-deja-vu-lnerability.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-02-03 |
| **Author** | Maddie Stone |
| **Reading time** | ~23 min (5197 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis), [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `variants`, `incomplete-patches`, `jscript`, `splwow64` |
| **CVEs** | [CVE-2014-9665](https://www.cve.org/CVERecord?id=CVE-2014-9665), [CVE-2018-8653](https://www.cve.org/CVERecord?id=CVE-2018-8653), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2020-0674](https://www.cve.org/CVERecord?id=CVE-2020-0674), [CVE-2020-0986](https://www.cve.org/CVERecord?id=CVE-2020-0986), [CVE-2020-15999](https://www.cve.org/CVERecord?id=CVE-2020-15999), [CVE-2020-6820](https://www.cve.org/CVERecord?id=CVE-2020-6820) |
| **Series** | [In-the-wild 0-day year in review](../../README.md#series-itw-year-review) — part 2 of 4 · ← [previous part](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.md) · [next part](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md) → |
| **Original post** | https://projectzero.google/2021/02/deja-vu-lnerability.html |

## Summary

Of the 2020 ITW 0-days, 25% were variants of already known bugs; analyses cases (JScript, Firefox, Chrome, splwow64) and argues for complete patches and variant analysis.

## Study checklist

- [ ] Vulnerability variants
- [ ] Incomplete patches
- [ ] Variant analysis as a defence

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Data and root cause analyses of 0-days exploited in the wild.

## Read first

- [🟢 148 Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.md "Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019")
- [🔴 169 In-the-Wild Series: Chrome Infinity Bug](../../posts/2021/169-2021-01-in-wild-series-chrome-infinity-bug.md "In-the-Wild Series: Chrome Infinity Bug")

## Read next (later posts that cite this one)

- [🟢 196 The More You Know, The More You Know You Don’t Know](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know")
- [🟡 198 An Autopsy on a Zombie In-the-Wild 0-day](../../posts/2022/198-2022-06-an-autopsy-on-zombie-in-wild-0-day.md "An Autopsy on a Zombie In-the-Wild 0-day")
- [🟢 200 2022 0-day In-the-Wild Exploitation…so far](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far")

<details><summary>Sections of the original post</summary>

- This vulnerability looks familiar 🤔
- Internet Explorer JScript CVE-2020-0674
- CVE-2018-8653
- CVE-2019-1367
- CVE-2019-1429
- CVE-2020-0674
- CVE-2020-0968
- Firefox CVE-2020-6820
- Chrome for Android CVE-2020-6572
- Windows splwow64 CVE-2020-0986
- Freetype CVE-2020-15999
- Apple Safari CVE-2020-27930
- Exploited 0-days not properly fixed… 😭
- Internet Explorer JScript CVE-2020-0674
- Google Chrome CVE-2019-13674
- Windows splwow64 CVE-2020-0986
- Correct and comprehensive patches

</details>

## External references cited

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)

**Talk / slides / video**

- [my talk at BluehatIL 2020 (YouTube)](https://www.youtube.com/watch?v=mC1Pwsdy814)
- [Ki Chan Ahn at OffensiveCon 2020](https://www.youtube.com/watch?v=fTNzylTMYks)

**Blog post / write-up**

- [Identifying vulnerabilities and protecting you phishing](https://www.blog.google/threat-analysis-group/identifying-vulnerabilities-and-protecting-you-phishing/)
- [Ie scripting flaw still a threat to unpatched systems analyzing cve 2018 8653](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/ie-scripting-flaw-still-a-threat-to-unpatched-systems-analyzing-cve-2018-8653/)
- [Great write-up from ByteRaptors](https://byteraptors.github.io/windows/exploitation/2020/05/24/sandboxescape.html)

**Project Zero RCA / material**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.md) · [Next post →](../../posts/2021/177-2021-03-in-wild-series-october-2020-0-day.md)
