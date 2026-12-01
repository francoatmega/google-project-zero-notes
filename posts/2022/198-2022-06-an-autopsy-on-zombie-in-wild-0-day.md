# 198 · An Autopsy on a Zombie In-the-Wild 0-day

🇧🇷 [Leia em português](198-2022-06-an-autopsy-on-zombie-in-wild-0-day.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-06-14 |
| **Author** | Maddie Stone |
| **Reading time** | ~11 min (2449 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis), [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `webkit`, `regression`, `zombie-bug` |
| **CVEs** | [CVE-2022-22600](https://www.cve.org/CVERecord?id=CVE-2022-22600), [CVE-2022-22620](https://www.cve.org/CVERecord?id=CVE-2022-22620) |
| **Original post** | https://projectzero.google/2022/06/an-autopsy-on-zombie-in-wild-0-day.html |

## Summary

Analysis of an ITW 0-day whose bug was a reverted/incomplete patch of an earlier vulnerability.

## Study checklist

- [ ] Regressions
- [ ] Root cause and variant analysis

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

## Read first

- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.md "Déjà vu-lnerability")

## Read next (later posts that cite this one)

- [🟢 200 2022 0-day In-the-Wild Exploitation…so far](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far")

<details><summary>Sections of the original post</summary>

- Getting Started
- The Previous Life
- The Autopsy
- The Zombie
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Blink rendering engine for chromium](https://blog.chromium.org/2013/04/blink-rendering-engine-for-chromium.html)

**Project Zero RCA / material**

- [CVE-2022-22620](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-22620.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/197-2022-05-release-of-technical-report-into-amd.md) · [Next post →](../../posts/2022/199-2022-06-curious-case-carrier-app.md)
