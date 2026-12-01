# 149 · Root Cause Analyses for 0-day In-the-Wild Exploits

🇧🇷 [Leia em português](149-2020-07-root-cause-analyses-for-0-day-in-wild.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-07-29 |
| **Author** | Maddie Stone |
| **Reading time** | ~3 min (777 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Techniques** | [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `root-cause-analysis`, `rca-template` |
| **CVEs** | [CVE-2019-1107](https://www.cve.org/CVERecord?id=CVE-2019-1107), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-13720](https://www.cve.org/CVERecord?id=CVE-2019-13720), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2019-1458](https://www.cve.org/CVERecord?id=CVE-2019-1458), [CVE-2019-2215](https://www.cve.org/CVERecord?id=CVE-2019-2215), [CVE-2019-7286](https://www.cve.org/CVERecord?id=CVE-2019-7286), [CVE-2019-7287](https://www.cve.org/CVERecord?id=CVE-2019-7287) |
| **Original post** | https://projectzero.google/2020/07/root-cause-analyses-for-0-day-in-wild.html |

## Summary

Start of publishing root cause analyses of ITW 0-days, with the template and goals.

## Study checklist

- [ ] RCA template
- [ ] Learning from ITW 0-days

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Data and root cause analyses of 0-days exploited in the wild.

<details><summary>Sections of the original post</summary>

- Posted by Maddie Stone, Project Zero

</details>

## External references cited

**Blog post / write-up**

- [Google's Threat Analysis Group](https://blog.google/threat-analysis-group)

**Project Zero RCA / material**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2019-7286](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-7286.html)
- [CVE-2019-7287](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-7287.html)
- [CVE-2019-1107](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-11707.html)
- [CVE 2019 1367](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1367.html)
- [CVE-2019-2215](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-2215.html)
- [CVE-2019-13720](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-13720.html)
- [CVE-2019-1458](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1458.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.md) · [Next post →](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md)
