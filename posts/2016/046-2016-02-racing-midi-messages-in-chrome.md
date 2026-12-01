# 046 · Racing MIDI messages in Chrome

🇧🇷 [Leia em português](046-2016-02-racing-midi-messages-in-chrome.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-02-04 |
| **Author** | Oliver Chang |
| **Reading time** | ~10 min (2308 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Winning races](../../TOPICS.md#techniques-race-winning) |
| **Keywords** | `chrome`, `web-midi`, `browser-process`, `vtable`, `guest-post` |
| **Original post** | https://projectzero.google/2016/02/racing-midi-messages-in-chrome.html |

## Summary

Guest post by Oliver Chang on a use-after-free in the Chrome browser process (Linux, Chrome OS, OS X) triggerable directly from the web without compromising the renderer, found during an IPC bug bash. Shows how to overwrite the vtable pointer.

## Study checklist

- [ ] Web MIDI and its implementation in the browser process
- [ ] Thread race conditions leading to UAF
- [ ] Exploiting the browser process directly from the web
- [ ] Overwriting a vtable pointer

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

<details><summary>Sections of the original post</summary>

- Background
- What’s this MIDI thing in my browser?
- The bugs
- Bug #1
- Bug #2
- Patches
- Overwriting the vtable pointer
- start.html
- haq.html
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/045-2016-01-raising-dead.md) · [Next post →](../../posts/2016/047-2016-02-the-definitive-guide-on-win32-to-nt.md)
