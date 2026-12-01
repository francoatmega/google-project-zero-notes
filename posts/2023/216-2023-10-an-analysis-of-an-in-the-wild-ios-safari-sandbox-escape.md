# 216 · An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit

🇧🇷 [Leia em português](216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-10-13 |
| **Author** | Ian Beer |
| **Reading time** | ~55 min (12756 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [GPU & graphics](../../TOPICS.md#components-gpu), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Full exploit chain](../../TOPICS.md#techniques-exploit-chain) |
| **Keywords** | `safari`, `webcontent`, `gpu-process`, `mach-messages`, `applem2scalercscdriver` |
| **CVEs** | [CVE-2023-28205](https://www.cve.org/CVERecord?id=CVE-2023-28205), [CVE-2023-28206](https://www.cve.org/CVERecord?id=CVE-2023-28206), [CVE-2023-32409](https://www.cve.org/CVERecord?id=CVE-2023-32409) |
| **Original post** | https://projectzero.google/2023/10/an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.html |

## Summary

Ian Beer analyses an ITW exploit stage that, from the Safari renderer, attacks the GPU process and builds IPCs implemented in JS to reach the kernel (AppleM2ScalerCSCDriver).

## Study checklist

- [ ] Safari process architecture
- [ ] Mach messages and custom IPC
- [ ] Pivot from renderer to GPU process to kernel

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🔴 133 Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md "Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution")
- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")

## Read next (later posts that cite this one)

- [🔴 232 Blasting Past Webp](../../posts/2025/232-2025-03-blasting-past-webp.md "Blasting Past Webp")

<details><summary>Sections of the original post</summary>

- By Ian Beer
- Setting the stage
- Part I - Mysterious Messages
- Down the rabbit hole
- The path less trodden
- Finding a way
- Defining features
- A pattern appears
- A strange argument
- Buffer lifecycles
- Buffer origins
- mapAsync
- unmap
- Destination unknown?
- To the core...
- Groom 2
- Overflow 1
- IPC 1 - MapAsync
- IPC 2 - Unmap
- IPC 3 - DrawNativeImage
- IPC 4 - CreateCDM
- Over and over - arbitrary read
- Arbitrary read IPC 1 & 2: MapAsync/Unmap
- Arbitrary read IPC 3: SetCTM
- Arbitrary read IPC 4: FillRect

</details>

## External references cited

**Paper / PDF**

- [Very useful helper functions](http://www.phrack.org/issues/70/3.html#article)
- [Thomas Dullien's weird machines paper](https://ieeexplore.ieee.org/document/8226852)

**Talk / slides / video**

- [Heapple Pie presentation](https://www.synacktiv.com/ressources/Sthack_2018_Heapple_Pie.pdf)

**Blog post / write-up**

- [Understanding apples binary property list format 281e6da00dbd](https://medium.com/@karaiskc/understanding-apples-binary-property-list-format-281e6da00dbd)
- [See no eval runtime code execution objc](https://codecolor.ist/2021/01/16/see-no-eval-runtime-code-execution-objc/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md) · [Next post →](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.md)
