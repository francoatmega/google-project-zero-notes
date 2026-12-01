# 047 · The Definitive Guide on Win32 to NT Path Conversion

🇧🇷 [Leia em português](047-2016-02-the-definitive-guide-on-win32-to-nt.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-02-29 |
| **Author** | James Forshaw |
| **Reading time** | ~21 min (4855 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Filesystem](../../TOPICS.md#components-filesystem) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `paths`, `dos-paths`, `nt-paths`, `unc`, `path-normalisation` |
| **Original post** | https://projectzero.google/2016/02/the-definitive-guide-on-win32-to-nt.html |

## Summary

Forshaw catalogues every DOS/Win32 path type (drive absolute/relative, rooted, UNC, local device, root local device) and how they are converted to NT paths, including the quirks that cause vulnerabilities.

## Study checklist

- [ ] DOS path types and conversion rules
- [ ] The \\?\, \\.\ and \??\ prefixes
- [ ] Normalisation, trailing dots/spaces
- [ ] Path validation bugs in applications

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- Posted by James Forshaw, path’ological reverse engineer.
- Background on the Relationship Between Win32 and NT Paths
- Types of DOS Path
- Drive Absolute
- Drive Relative
- Rooted
- Relative
- UNC Absolute
- Local Device
- Root Local Device
- Bypassing Device and UNC Path Checks
- Conclusions
- Example Program

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/046-2016-02-racing-midi-messages-in-chrome.md) · [Next post →](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.md)
