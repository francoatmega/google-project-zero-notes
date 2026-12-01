# 059 · Breaking the Chain

🇧🇷 [Leia em português](059-2016-11-breaking-chain.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-11-29 |
| **Author** | James Forshaw |
| **Reading time** | ~12 min (2756 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Sandbox](../../TOPICS.md#components-sandbox), [Browser](../../TOPICS.md#components-browser), [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Techniques** | [Attack surface reduction](../../TOPICS.md#techniques-attack-surface-reduction) |
| **Keywords** | `win32k-lockdown`, `chrome`, `flash`, `ppapi` |
| **Original post** | https://projectzero.google/2016/11/breaking-chain.html |

## Summary

Forshaw describes the work to disable Win32k calls in Chrome processes (including Flash/PPAPI), reducing the kernel attack surface reachable from the sandbox.

## Study checklist

- [ ] Win32k lockdown (System Call Disable Policy)
- [ ] Kernel surface from the renderer
- [ ] Challenges with Flash and DRM

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>

## Read first

- [🟡 027 Significant Flash exploit mitigations are live in v18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.md "Significant Flash exploit mitigations are live in v18.0.0.209")
- [🟡 035 Windows 10^H^H Symbolic Link Mitigations](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations")

## Read next (later posts that cite this one)

- [🔴 138 Escaping the Chrome Sandbox with RIDL](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.md "Escaping the Chrome Sandbox with RIDL")

<details><summary>Sections of the original post</summary>

- The Problem with Win32k
- The Problems with Flash in Chrome
- Analysing the Problem
- Doomed Rights Management
- Avoiding #yolosec
- Wrap Up
- Thanks

</details>

## External references cited

**Blog post / write-up**

- [Disclosing vulnerabilities to protect](https://security.googleblog.com/2016/10/disclosing-vulnerabilities-to-protect.html)
- [Trustworthy Computing Memo](https://www.wired.com/2002/01/bill-gates-trustworthy-computing/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/058-2016-10-taskt-considered-harmful.md) · [Next post →](../../posts/2016/060-2016-12-bitunmap-attacking-android-ashmem.md)
