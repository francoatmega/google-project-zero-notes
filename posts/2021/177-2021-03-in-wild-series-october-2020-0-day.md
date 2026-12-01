# 177 · In-the-Wild Series: October 2020 0-day discovery

🇧🇷 [Leia em português](177-2021-03-in-wild-series-october-2020-0-day.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-03-18 |
| **Author** | Maddie Stone |
| **Reading time** | ~4 min (969 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow), [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `in-the-wild-series`, `october-2020` |
| **CVEs** | [CVE-2020-15999](https://www.cve.org/CVERecord?id=CVE-2020-15999), [CVE-2020-16009](https://www.cve.org/CVERecord?id=CVE-2020-16009), [CVE-2020-16010](https://www.cve.org/CVERecord?id=CVE-2020-16010), [CVE-2020-17087](https://www.cve.org/CVERecord?id=CVE-2020-17087), [CVE-2020-27930](https://www.cve.org/CVERecord?id=CVE-2020-27930), [CVE-2020-27932](https://www.cve.org/CVERecord?id=CVE-2020-27932), [CVE-2020-27950](https://www.cve.org/CVERecord?id=CVE-2020-27950) |
| **Series** | [In-the-Wild Series (2020 watering hole)](../../README.md#series-itw-series-2020) — part 7 of 7 · ← [previous part](../../posts/2021/167-2021-01-in-wild-series-android-post-exploitation.md) |
| **Original post** | https://projectzero.google/2021/03/in-wild-series-october-2020-0-day.html |

## Summary

The same group came back with 7 0-days (Chrome, Android, Windows, iOS); a summary of what happened.

## Study checklist

- [ ] October 2020 campaign
- [ ] How fast 0-days are swapped

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

## Read first

- [🟡 167 In-the-Wild Series: Android Post-Exploitation](../../posts/2021/167-2021-01-in-wild-series-android-post-exploitation.md "In-the-Wild Series: Android Post-Exploitation")
- [🟢 171 Introducing the In-the-Wild Series](../../posts/2021/171-2021-01-introducing-in-wild-series.md "Introducing the In-the-Wild Series")

<details><summary>Sections of the original post</summary>

- What happened
- The exploits
- Conclusion

</details>

## External references cited

**Project Zero RCA / material**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2020-15999](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-15999.html)
- [CVE-2020-17087](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-17087.html)
- [CVE-2020-16009](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-16009.html)
- [CVE-2020-16010](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-16010.html)
- [CVE-2020-27930](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27930.html)
- [CVE-2020-27950](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27950.html)
- [CVE-2020-27932](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27932.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/176-2021-02-deja-vu-lnerability.md) · [Next post →](../../posts/2021/178-2021-04-who-contains-containers.md)
