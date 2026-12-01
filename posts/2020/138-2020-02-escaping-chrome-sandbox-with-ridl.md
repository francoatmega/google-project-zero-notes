# 138 · Escaping the Chrome Sandbox with RIDL

🇧🇷 [Leia em português](138-2020-02-escaping-chrome-sandbox-with-ridl.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-02-15 |
| **Author** | Stephen Röttger |
| **Reading time** | ~12 min (2657 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [CPU microarchitecture](../../TOPICS.md#components-cpu), [Browser](../../TOPICS.md#components-browser), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Side channel / hardware bug](../../TOPICS.md#bug_classes-side-channel) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Speculative execution](../../TOPICS.md#techniques-speculative-execution) |
| **Keywords** | `ridl`, `mds`, `mfbds`, `taa`, `chrome` |
| **Original post** | https://projectzero.google/2020/02/escaping-chrome-sandbox-with-ridl.html |

## Summary

Microarchitectural leaks (RIDL/MFBDS, TAA) can read other processes' memory and be used to escape the Chrome sandbox.

## Study checklist

- [ ] MDS / RIDL / TAA
- [ ] Cross-process leaks
- [ ] Hyper-threading and microcode

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [SafeSide (Google)](https://github.com/google/safeside) — Small, runnable demonstrations of Spectre-style speculative execution leaks. <sub>lab · intermediate</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — The original Meltdown and Spectre papers, FAQ and links to PoCs. <sub>reading · advanced</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

## Read first

- [🟢 059 Breaking the Chain](../../posts/2016/059-2016-11-breaking-chain.md "Breaking the Chain")
- [🔴 112 Trashing the Flow of Data](../../posts/2019/112-2019-05-trashing-flow-of-data.md "Trashing the Flow of Data")

<details><summary>Sections of the original post</summary>

- Background
- RIDL
- Microarchitectural Fill Buffer Data Sampling (MFBDS)
- TSX Asynchronous Abort (TAA)
- Summary

</details>

## External references cited

**Paper / PDF**

- [Paper](https://mdsattacks.com/files/ridl.pdf)

**Talk / slides / video**

- [Slides](https://mdsattacks.com/slides/slides.html)

**Blog post / write-up**

- [Intel’s deep dive](https://software.intel.com/security-software-guidance/insights/deep-dive-intel-analysis-microarchitectural-data-sampling)
- [RIDL and ZombieLoad](https://github.com/pietroborrello/RIDL-and-ZombieLoad)
- [MLPDS exploit](https://gamozolabs.github.io/metrology/2019/12/30/load-port-monitor.html#multi-architectural-load-port-data-sampling-mlpds)
- [Navigation preload](https://developers.google.com/web/updates/2017/02/navigation-preload)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.md) · [Next post →](../../posts/2020/139-2020-04-tfw-you-get-really-excited-you-patch.md)
