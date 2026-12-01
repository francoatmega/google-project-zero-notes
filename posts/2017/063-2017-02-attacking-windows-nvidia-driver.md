# 063 · Attacking the Windows NVIDIA Driver

🇧🇷 [Leia em português](063-2017-02-attacking-windows-nvidia-driver.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-02-14 |
| **Author** | Oliver Chang |
| **Reading time** | ~8 min (1796 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [GPU & graphics](../../TOPICS.md#components-gpu) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `nvidia`, `wddm`, `dxgkddiescape`, `chrome-gpu-process` |
| **Original post** | https://projectzero.google/2017/02/attacking-windows-nvidia-driver.html |

## Summary

Oliver Chang analyses the attack surface of the NVIDIA kernel driver (WDDM: DxgkDdiEscape etc.) and several bugs found, discussing vectors from Chrome's GPU process.

## Study checklist

- [ ] WDDM interfaces (Escape, SubmitBuffer)
- [ ] Incorrect validation of user input
- [ ] GPU driver attack surface

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>

<details><summary>Sections of the original post</summary>

- Kernel WDDM interfaces
- DxgkDdiEscape
- DxgkDdiSubmitBufferVirtual
- Others
- Exposed devices
- More interesting bugs
- NvStreamKms
- Incorrect validation in UVMLiteController
- Remote attack vector?
- NVIDIA’s response
- Timeline
- Patch gap
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [372.90 win10 win8 win7 desktop release notes](http://us.download.nvidia.com/Windows/372.90/372.90-win10-win8-win7-desktop-release-notes.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/062-2017-02-lifting-hyper-visor-bypassing-samsungs.md) · [Next post →](../../posts/2017/064-2017-03-project-zero-prize-conclusion.md)
