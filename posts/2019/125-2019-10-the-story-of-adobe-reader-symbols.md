# 125 · The story of Adobe Reader symbols

🇧🇷 [Leia em português](125-2019-10-the-story-of-adobe-reader-symbols.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-10-08 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~9 min (2142 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin), [Fonts](../../TOPICS.md#components-fonts) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `adobe-reader`, `debug-symbols`, `crash-triage` |
| **Series** | [Adobe Reader symbols](../../README.md#series-adobe-reader-symbols) — part 1 of 2 · [next part](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.md) → |
| **Original post** | https://projectzero.google/2019/10/the-story-of-adobe-reader-symbols.html |

## Summary

Jurczyk discovers old Unix builds of Reader with debug symbols and shows how to use them to understand components and triage crashes.

## Study checklist

- [ ] Reverse engineering with symbols
- [ ] Alternative sources of symbols
- [ ] Crash triage

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")

## Read next (later posts that cite this one)

- [🟡 134 Part II: Returning to Adobe Reader symbols on macOS](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.md "Part II: Returning to Adobe Reader symbols on macOS")
- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")

<details><summary>Sections of the original post</summary>

- Adobe Reader debug symbols
- Putting the symbols to use

</details>

## External references cited

**Paper / PDF**

- [Infiltrate 2016 Pwning Adobe Reader with XFA](https://github.com/bitshifter123/arpwn/blob/master/slidedecks/Infiltrate_2016_-_Pwning_Adobe_Reader_with_XFA.pdf)

**Talk / slides / video**

- [One font vulnerability to rule them all](https://j00ru.vexillium.org/slides/2015/recon.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/124-2019-09-windows-exploitation-tricks-spoofing.md) · [Next post →](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md)
