# 242 · Thinking Outside The Box [dusted off draft from 2017]

🇧🇷 [Leia em português](242-2025-12-thinking-outside-the-box.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-12-16 |
| **Author** | Jann Horn |
| **Reading time** | ~10 min (2341 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Hypervisor / VM](../../TOPICS.md#components-hypervisor), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [VM escape](../../TOPICS.md#techniques-vm-escape) |
| **Keywords** | `virtualbox`, `packet-heap`, `dusted-off-draft` |
| **CVEs** | [CVE-2017-3558](https://www.cve.org/CVERecord?id=CVE-2017-3558) |
| **Original post** | https://projectzero.google/2025/12/thinking-outside-the-box.html |

## Summary

An old draft by Jann Horn: a VirtualBox VM escape (CVE-2017-3558) via the network packet heap up to the host process.

## Study checklist

- [ ] VirtualBox packet heap
- [ ] From VM to host userspace

## Read next (later posts that cite this one)

- [🟢 243 Welcome to the new Project Zero Blog](../../posts/2025/243-2025-12-welcome.md "Welcome to the new Project Zero Blog")

<details><summary>Sections of the original post</summary>

- Preface
- Introduction
- The packet heap in VirtualBox
- The Vulnerability
- Exploitation: Going up to host userspace
- Conclusion [from the future]

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/241-2025-12-android-itw-dng.md) · [Next post →](../../posts/2025/243-2025-12-welcome.md)
