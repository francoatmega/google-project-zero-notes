# 032 · Attacking ECMAScript Engines with Redefinition

🇧🇷 [Leia em português](032-2015-08-attacking-ecmascript-engines-with.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-08-17 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~9 min (2075 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.md#bug_classes-type-confusion) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review), [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `ecmascript`, `redefinition`, `valueof`, `proxies`, `flash`, `bug-class` |
| **CVEs** | [CVE-2013-0765](https://www.cve.org/CVERecord?id=CVE-2013-0765), [CVE-2015-0305](https://www.cve.org/CVERecord?id=CVE-2015-0305), [CVE-2015-0327](https://www.cve.org/CVERecord?id=CVE-2015-0327), [CVE-2015-3039](https://www.cve.org/CVERecord?id=CVE-2015-3039), [CVE-2015-3077](https://www.cve.org/CVERecord?id=CVE-2015-3077), [CVE-2015-3119](https://www.cve.org/CVERecord?id=CVE-2015-3119), [CVE-2015-3120](https://www.cve.org/CVERecord?id=CVE-2015-3120), [CVE-2015-5119](https://www.cve.org/CVERecord?id=CVE-2015-5119) |
| **Original post** | https://projectzero.google/2015/08/attacking-ecmascript-engines-with.html |

## Summary

Describes the "redefinition" bug class in ECMAScript: native code assumes functions/properties behave a certain way, but the attacker can redefine them (valueOf, toString, proxies, watches, subclassing). 24 bugs in Flash.

## Study checklist

- [ ] User callbacks during native code
- [ ] Conversion operators (valueOf/toString)
- [ ] Proxy objects and watches
- [ ] Use-after-free from side effects

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. <sub>CTF / wargame · advanced</sub>

## Read next (later posts that cite this one)

- [🟡 039 Revisiting Apple IPC: (1) Distributed Objects](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.md "Revisiting Apple IPC: (1) Distributed Objects")

<details><summary>Sections of the original post</summary>

- ECMAScript Redefinition
- Past Redefinition Bugs
- Equality Operator
- CVE-2015-3077
- CVE-2015-0305
- Proxy Objects
- CVE-2015-0327
- Conversion Operators
- CVE-2015-3039
- Watches
- CVE-2015-3120
- CVE-2015-3119
- Subclassing
- Resolution Methods
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [R7 2015 04 disclosure mozilla firefox proxy prototype rce cve 2014 8636](https://community.rapid7.com/community/metasploit/blog/2015/03/23/r7-2015-04-disclosure-mozilla-firefox-proxy-prototype-rce-cve-2014-8636)
- [CVE-2015-0349](http://www.zerodayinitiative.com/advisories/ZDI-15-134/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.md) · [Next post →](../../posts/2015/033-2015-08-three-bypasses-and-fix-for-one-of.md)
