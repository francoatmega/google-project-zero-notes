# 148 · Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019

🇧🇷 [Leia em português](148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-07-29 |
| **Author** | Maddie Stone |
| **Reading time** | ~13 min (3020 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `0day-itw`, `year-in-review`, `detection` |
| **CVEs** | [CVE-2019-0676](https://www.cve.org/CVERecord?id=CVE-2019-0676), [CVE-2019-0703](https://www.cve.org/CVERecord?id=CVE-2019-0703), [CVE-2019-0797](https://www.cve.org/CVERecord?id=CVE-2019-0797), [CVE-2019-0808](https://www.cve.org/CVERecord?id=CVE-2019-0808), [CVE-2019-1132](https://www.cve.org/CVERecord?id=CVE-2019-1132), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2019-2215](https://www.cve.org/CVERecord?id=CVE-2019-2215) |
| **Series** | [In-the-wild 0-day year in review](../../README.md#series-itw-year-review) — part 1 of 4 · [next part](../../posts/2021/176-2021-02-deja-vu-lnerability.md) → |
| **Original post** | https://projectzero.google/2020/07/detection-deficit-year-in-review-of-0.html |

## Summary

Review of 2019 ITW 0-days: by vendor, a Microsoft deep dive (JScript), who detects them and the detection deficit on mobile.

## Study checklist

- [ ] Tracking ITW 0-days
- [ ] Variants and incomplete patches
- [ ] Detection on mobile

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Data and root cause analyses of 0-days exploited in the wild.

## Read first

- [🔴 123 JSC Exploits](../../posts/2019/123-2019-08-jsc-exploits.md "JSC Exploits")

## Read next (later posts that cite this one)

- [🟢 171 Introducing the In-the-Wild Series](../../posts/2021/171-2021-01-introducing-in-wild-series.md "Introducing the In-the-Wild Series")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.md "Déjà vu-lnerability")
- [🟢 196 The More You Know, The More You Know You Don’t Know](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know")

<details><summary>Sections of the original post</summary>

- The Basics
- 0-days by Vendor
- Microsoft Deep-Dive
- Internet Explorer JScript 0-days CVE-2019-1367 and CVE-2019-1429
- Memory Corruption
- More Thoughts on Detection
- Who is doing the detecting?
- “Clandestine” 0-day reporting
- 0-day Detection on Mobile Platforms
- Detection on Other Platforms
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Smashing the Stack for Fun and Profit](http://phrack.org/issues/49/14.html)

**Blog post / write-up**

- [Identifying vulnerabilities and protecting you phishing](https://www.blog.google/threat-analysis-group/identifying-vulnerabilities-and-protecting-you-phishing/)

**Project Zero RCA / material**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE 2019 1367](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1367.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/147-2020-07-mms-exploit-part-3-constructing-primitives.md) · [Next post →](../../posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.md)
