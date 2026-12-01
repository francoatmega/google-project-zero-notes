# 183 · Understanding Network Access in Windows AppContainers

🇧🇷 [Leia em português](183-2021-08-understanding-network-access-windows-app.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-08-19 |
| **Author** | James Forshaw |
| **Reading time** | ~35 min (8076 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Network stack & protocols](../../TOPICS.md#components-network), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `wfp`, `windows-filtering-platform`, `appcontainer`, `firewall`, `capabilities` |
| **Original post** | https://projectzero.google/2021/08/understanding-network-access-windows-app.html |

## Summary

The architecture of the Windows Filtering Platform (layers, filters, callout drivers) and how capabilities restrict networking in AppContainers, with bugs found.

## Study checklist

- [ ] Windows Filtering Platform
- [ ] AppContainer capabilities
- [ ] Inspecting firewall configuration

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager and tools to analyse Windows sandboxes, tokens, RPC and COM.

<details><summary>Sections of the original post</summary>

- Windows Firewall Architecture Primer
- Layers, Sublayers and Filters
- Filter Conditions
- Inspecting the Firewall Configuration
- Layer Configuration
- Filter Configuration
- Callout Drivers
- AppContainer Network Restrictions
- Client Capabilities
- Server Capabilities
- Localhost Access
- Conclusions

</details>

## External references cited

**Blog post / write-up**

- [Find wfp callouts](https://codemachine.com/articles/find_wfp_callouts.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/182-2021-06-an-epyc-escape-case-study-of-kvm.md) · [Next post →](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.md)
