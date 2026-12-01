# 042 · Windows Sandbox Attack Surface Analysis

🇧🇷 [Leia em português](042-2015-11-windows-sandbox-attack-surface-analysis.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-11-18 |
| **Author** | James Forshaw |
| **Reading time** | ~7 min (1691 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Sandbox](../../TOPICS.md#components-sandbox) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `sandbox-attacksurface-analysis-tools`, `tokenviewer`, `gethandles` |
| **Original post** | https://projectzero.google/2015/11/windows-sandbox-attack-surface-analysis.html |

## Summary

Forshaw releases his tools (sandbox-attacksurface-analysis-tools) to enumerate what a sandboxed process can access: files, registry, objects, handles, tokens and mitigations.

## Study checklist

- [ ] Attack surface enumeration (Check* tools)
- [ ] TokenViewer, GetHandles, DumpProcessMitigations
- [ ] Automating regression detection

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager and tools to analyse Windows sandboxes, tokens, RPC and COM.

## Read first

- [🟡 008 Did the “Man With No Name” Feel Insecure?](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.md "Did the “Man With No Name” Feel Insecure?")

<details><summary>Sections of the original post</summary>

- Background
- The Check* Tools
- And the Best of the Rest
- DumpProcessMitigations
- EditSection
- GetHandles
- TokenViewer
- Wrapup

</details>

## External references cited

**Talk / slides / video**

- [presentation (YouTube)](https://www.youtube.com/watch?v=TN7429iGMU8)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools](https://github.com/google/sandbox-attacksurface-analysis-tools)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/041-2015-11-hack-galaxy-hunting-bugs-in-samsung.md) · [Next post →](../../posts/2015/043-2015-12-between-rock-and-hard-link.md)
