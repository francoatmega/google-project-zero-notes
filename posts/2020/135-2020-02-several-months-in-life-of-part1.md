# 135 · A day^W^W Several months in the life of Project Zero - Part 1: The Chrome bug of suffering

🇧🇷 [Leia em português](135-2020-02-several-months-in-life-of-part1.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-02-11 |
| **Author** | Sergei Glazunov and Mark Brand |
| **Reading time** | ~14 min (3199 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `chrome`, `httpcache`, `root-cause-analysis`, `flaky-crash` |
| **Series** | [Several months in the life of Project Zero](../../README.md#series-chrome-suffering) — part 1 of 2 · [next part](../../posts/2020/136-2020-02-several-months-in-life-of-part2.md) → |
| **Original post** | https://projectzero.google/2020/02/several-months-in-life-of-part1.html |

## Summary

Investigating a rare Chrome Android crash in HttpCache::Transaction until the root cause is found.

## Study checklist

- [ ] Reproducing intermittent crashes
- [ ] Chrome's HttpCache
- [ ] Root cause analysis

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 136 A day^W^W Several months in the life of Project Zero - Part 2: The Chrome exploit of suffering](../../posts/2020/136-2020-02-several-months-in-life-of-part2.md "A day^W^W Several months in the life of Project Zero - Part 2: The Chrome exploit of suffering")

<details><summary>Sections of the original post</summary>

- Introduction
- Chapter 1: The Test-case
- Chapter 2: HttpCache::Transaction
- Chapter 3: It lives!
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Chrome’s tracing](https://www.chromium.org/developers/how-tos/trace-event-profiling-tool)
- [Part1 anim1.png](https://1.bp.blogspot.com/-RoSYTFnTrrI/XkMWbFWrmCI/AAAAAAAAC_A/a_vGTwjB3iYiJjSGpb_cBE29zDVf_jUWgCEwYBhgL/s1600/part1_anim1.png)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.md) · [Next post →](../../posts/2020/136-2020-02-several-months-in-life-of-part2.md)
