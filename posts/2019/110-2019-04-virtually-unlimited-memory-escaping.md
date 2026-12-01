# 110 · Virtually Unlimited Memory: Escaping the Chrome Sandbox

🇧🇷 [Leia em português](110-2019-04-virtually-unlimited-memory-escaping.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-04-11 |
| **Author** | Mark Brand |
| **Reading time** | ~16 min (3768 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain), [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass) |
| **Keywords** | `chrome`, `mojo`, `browser-process`, `full-chain` |
| **CVEs** | [CVE-2019-5782](https://www.cve.org/CVERecord?id=CVE-2019-5782) |
| **Original post** | https://projectzero.google/2019/04/virtually-unlimited-memory-escaping.html |

## Summary

Mark Brand builds a full Chrome chain: a renderer bug plus a UAF in the browser process via Mojo, with steps for trigger, replacement, info leaks and ASLR bypass.

## Study checklist

- [ ] Mojo IPC and privileged interfaces
- [ ] UAF in the browser process
- [ ] Chained info leaks
- [ ] Full chain from renderer to browser

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>

## Read next (later posts that cite this one)

- [🔴 169 In-the-Wild Series: Chrome Infinity Bug](../../posts/2021/169-2021-01-in-wild-series-chrome-infinity-bug.md "In-the-Wild Series: Chrome Infinity Bug")

<details><summary>Sections of the original post</summary>

- Introduction
- Getting started
- Exploiting the renderer
- Talking to the Browser Process
- The bug
- Step 1: A Trigger
- Step 2: Replacement
- Step 3: Information Leak
- Step 4: Information Leak (round #2)
- Step 5: ASLR Bypass
- Roadmap
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.md) · [Next post →](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.md)
