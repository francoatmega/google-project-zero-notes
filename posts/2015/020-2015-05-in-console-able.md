# 020 · In-Console-Able

🇧🇷 [Leia em português](020-2015-05-in-console-able.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-05-04 |
| **Author** | James Forshaw |
| **Reading time** | ~12 min (2689 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `job-objects`, `console-driver`, `conhost`, `chrome` |
| **Original post** | https://projectzero.google/2015/05/in-console-able.html |

## Summary

An unpatched Windows 8.1 bug in the console driver allows escaping restrictive job objects, useful for Chrome sandbox escape chains; includes how to test the exploit inside a renderer.

## Study checklist

- [ ] Job objects and process creation restrictions
- [ ] The console driver (conhost) and its surface
- [ ] Testing code inside the Chrome renderer
- [ ] Fragility of user-mode sandboxes on Windows

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

## Read next (later posts that cite this one)

- [🟡 140 You Won't Believe what this One Line Change Did to the Chrome Sandbox](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.md "You Won't Believe what this One Line Change Did to the Chrome Sandbox")

<details><summary>Sections of the original post</summary>

- Windows Job Objects
- Console Driver Vulnerability
- Exploiting the Issue in a Chrome Renderer
- Custom Test Code in a Renderer
- Testing the Exploit
- Capturing New Process
- Conclusions

</details>

## External references cited

**Talk / slides / video**

- [Windows Sandbox Paradox (SC2015).mp4](https://ia601501.us.archive.org/15/items/shmoocon-2015-videos-playlist/Windows%20Sandbox%20Paradox%20%5BSC2015%5D.mp4)
- [The windows sandbox paradox](http://nullcon.net/website/archives/ppt/goa-15/the-windows-sandbox-paradox.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/019-2015-04-a-tale-of-two-exploits.md) · [Next post →](../../posts/2015/021-2015-06-dude-wheres-my-heap.md)
