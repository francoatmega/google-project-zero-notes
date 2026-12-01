# 008 · Did the “Man With No Name” Feel Insecure?

🇧🇷 [Leia em português](008-2014-10-did-man-with-no-name-feel-insecure.pt-BR.md)

| | |
|---|---|
| **Date** | 2014-10-20 |
| **Author** | James Forshaw |
| **Reading time** | ~7 min (1611 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Kernel](../../TOPICS.md#components-kernel), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `chrome`, `object-manager`, `security-descriptors`, `shared-memory` |
| **CVEs** | [CVE-2014-3196](https://www.cve.org/CVERecord?id=CVE-2014-3196) |
| **Original post** | https://projectzero.google/2014/10/did-man-with-no-name-feel-insecure.html |

## Summary

James Forshaw analyses a Chrome-on-Windows bug involving unnamed shared memory sections and kernel object permissions, revealing a little-known Object Manager security detail that enabled part of a sandbox escape chain.

## Study checklist

- [ ] Windows Object Manager: named vs. unnamed objects
- [ ] Security descriptors and duplicated handles
- [ ] Chrome sandbox on Windows
- [ ] First stage of a sandbox escape chain

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🟢 042 Windows Sandbox Attack Surface Analysis](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.md "Windows Sandbox Attack Surface Analysis")

## External references cited

**Blog post / write-up**

- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2014/007-2014-10-more-mac-os-x-and-iphone-sandbox.md) · [Next post →](../../posts/2014/009-2014-11-project-zero-patch-tuesday-roundup.md)
