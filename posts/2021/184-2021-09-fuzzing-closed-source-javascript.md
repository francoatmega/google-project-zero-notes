# 184 · Fuzzing Closed-Source JavaScript Engines with Coverage Feedback

🇧🇷 [Leia em português](184-2021-09-fuzzing-closed-source-javascript.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-09-14 |
| **Author** | Ivan Fratric |
| **Reading time** | ~13 min (2978 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `fuzzilli`, `tinyinst`, `jackalope`, `jscript9`, `closed-source-fuzzing` |
| **CVEs** | [CVE-2021-26419](https://www.cve.org/CVERecord?id=CVE-2021-26419), [CVE-2021-31959](https://www.cve.org/CVERecord?id=CVE-2021-31959), [CVE-2021-34480](https://www.cve.org/CVERecord?id=CVE-2021-34480) |
| **Original post** | https://projectzero.google/2021/09/fuzzing-closed-source-javascript.html |

## Summary

Ivan Fratric combines Fuzzilli + TinyInst and coverage-guided grammar fuzzing to fuzz closed-source engines (jscript9), with results.

## Study checklist

- [ ] Binary instrumentation (TinyInst)
- [ ] Fuzzilli with closed-source targets
- [ ] Grammar-based mutation

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Coverage-guided JavaScript engine fuzzer based on an intermediate language (FuzzIL).
- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Binary, coverage-guided fuzzer for Windows, macOS, Linux and Android (closed-source targets).
- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Lightweight dynamic instrumentation library used to collect coverage from closed-source code.

## Read next (later posts that cite this one)

- [🟡 252 On the Effectiveness of Mutational Grammar Fuzzing](../../posts/2026/252-2026-03-mutational-grammar-fuzzing.md "On the Effectiveness of Mutational Grammar Fuzzing")

<details><summary>Sections of the original post</summary>

- Introduction or “when you can’t beat them, join them”
- Approach 1: Fuzzilli + TinyInst
- Approach 2: Grammar-based mutation fuzzing with Jackalope
- Results
- Limitations and improvement ideas
- Conclusion

</details>

## External references cited

**Talk / slides / video**

- [OffensiveCon talk](https://www.youtube.com/watch?v=OHjq9Y66yfc)

**Blog post / write-up**

- [The future of internet explorer on windows 10 is in microsoft edge](https://blogs.windows.com/windowsexperience/2021/05/19/the-future-of-internet-explorer-on-windows-10-is-in-microsoft-edge/)
- [Swift cmake examples](https://github.com/compnerd/swift-cmake-examples)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/183-2021-08-understanding-network-access-windows-app.md) · [Next post →](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md)
