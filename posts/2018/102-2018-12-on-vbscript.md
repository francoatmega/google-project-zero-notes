# 102 · On VBScript

🇧🇷 [Leia em português](102-2018-12-on-vbscript.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-19 |
| **Author** | Ivan Fratric |
| **Reading time** | ~12 min (2711 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `vbscript`, `internet-explorer`, `domato` |
| **CVEs** | [CVE-2018-8174](https://www.cve.org/CVERecord?id=CVE-2018-8174), [CVE-2018-8373](https://www.cve.org/CVERecord?id=CVE-2018-8373) |
| **Original post** | https://projectzero.google/2018/12/on-vbscript.html |

## Summary

Although disabled by default in IE, VBScript kept being used in ITW 0-days. Ivan Fratric fuzzes the VBScript engine with Domato and discusses the bugs found and why this surface remains relevant.

## Study checklist

- [ ] VBScript attack surface on Windows
- [ ] Grammar-based fuzzing of scripting languages
- [ ] ITW 0-days in legacy engines

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. <sub>course · intermediate</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/domato](https://github.com/googleprojectzero/domato) — Grammar-based DOM fuzzer, also used for VBScript and other languages.

## Read first

- [🔴 080 aPAColypse now: Exploiting Windows 10 in a Local Network with WPAD/PAC and JScript](../../posts/2017/080-2017-12-apacolypse-now-exploiting-windows-10-in.md "aPAColypse now: Exploiting Windows 10 in a Local Network with WPAD/PAC and JScript")

## External references cited

**Blog post / write-up**

- [Update disabling vbscript internet explorer 11](https://blogs.windows.com/msedgedev/2017/07/07/update-disabling-vbscript-internet-explorer-11/#rwFwvJ9JSX18pj2h.97)
- [Use after free uaf vulnerability cve 2018 8373 in vbscript engine affects internet explorer to run shellcode](https://blog.trendmicro.com/trendlabs-security-intelligence/use-after-free-uaf-vulnerability-cve-2018-8373-in-vbscript-engine-affects-internet-explorer-to-run-shellcode/)
- [Its time to terminate the terminator](https://www.thezdi.com/blog/2018/5/15/its-time-to-terminate-the-terminator)
- [From a patched itw 0day to remote code execution part i from patch to new 0day](http://blogs.360.cn/post/from-a-patched-itw-0day-to-remote-code-execution-part-i-from-patch-to-new-0day.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/101-2018-12-searching-statically-linked-vulnerable.md) · [Next post →](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.md)
