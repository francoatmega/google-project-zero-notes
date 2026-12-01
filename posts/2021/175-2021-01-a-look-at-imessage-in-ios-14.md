# 175 · A Look at iMessage in iOS 14

🇧🇷 [Leia em português](175-2021-01-a-look-at-imessage-in-ios-14.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-01-28 |
| **Author** | Samuel Groß |
| **Reading time** | ~21 min (4926 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Techniques** | [Sandboxing design](../../TOPICS.md#techniques-sandboxing) |
| **Keywords** | `imessage`, `blastdoor`, `dyld-shared-cache`, `throttling`, `isa-pac` |
| **Original post** | https://projectzero.google/2021/01/a-look-at-imessage-in-ios-14.html |

## Summary

Analysis of iMessage's new defences in iOS 14: the sandboxed BlastDoor parsing service, shared cache re-randomisation and exponential throttling against brute force.

## Study checklist

- [ ] BlastDoor and parsing isolation
- [ ] dyld shared cache reslide
- [ ] Throttling against crash oracles
- [ ] ISA PAC in Objective-C

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read first

- [🟡 113 The Fully Remote Attack Surface of the iPhone](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.md "The Fully Remote Attack Surface of the iPhone")
- [🔴 131 Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.md "Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641")
- [🔴 132 Remote iPhone Exploitation Part 2: Bringing Light into the Darkness -- a Remote ASLR Bypass](../../posts/2020/132-2020-01-remote-iphone-exploitation-part-2.md "Remote iPhone Exploitation Part 2: Bringing Light into the Darkness -- a Remote ASLR Bypass")

## Read next (later posts that cite this one)

- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")
- [🔴 232 Blasting Past Webp](../../posts/2025/232-2025-03-blasting-past-webp.md "Blasting Past Webp")

<details><summary>Sections of the original post</summary>

- Overview
- 1. The BlastDoor Service
- 2. Re-randomization of the Dyld Shared Cache Region
- 3. Exponential Throttling to Slow Down Brute Force Attacks
- The BlastDoor Service
- Sandboxing
- Crash Monitoring?
- Shared Cache Resliding
- Exponential Throttling
- (Upcoming?) ObjectiveC ISA PAC
- Conclusion
- Attachment 1: blastdoor.sb

</details>

## External references cited

**Blog post / write-up**

- [The Great iPwn](https://citizenlab.ca/2020/12/the-great-ipwn-journalists-hacked-with-suspected-nso-group-imessage-zero-click-exploit/)
- [Dyld shared cache](https://iphonedevwiki.net/index.php/Dyld_shared_cache)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.md) · [Next post →](../../posts/2021/176-2021-02-deja-vu-lnerability.md)
