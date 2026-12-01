# 217 · First handset with MTE on the market

🇧🇷 [Leia em português](217-2023-11-first-handset-with-mte-on-market.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-11-03 |
| **Author** | Mark Brand |
| **Reading time** | ~8 min (1757 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Memory tagging (MTE)](../../TOPICS.md#techniques-mte) |
| **Keywords** | `pixel-8`, `arm`, `chrome` |
| **Series** | [MTE As Implemented](../../README.md#series-mte-as-implemented) — part 5 of 5 · ← [previous part](../../posts/2023/214-2023-08-summary-mte-as-implemented.md) |
| **Original post** | https://projectzero.google/2023/11/first-handset-with-mte-on-market.html |

## Summary

With the Pixel 8, MTE becomes available in production; Mark Brand shows how to enable MTE system-wide and in Chrome, and the results of daily use.

## Study checklist

- [ ] Enabling MTE on Android
- [ ] MTE in Chrome
- [ ] Bugs found through daily use

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🟢 214 Summary: MTE As Implemented](../../posts/2023/214-2023-08-summary-mte-as-implemented.md "Summary: MTE As Implemented")
- [🔴 212 MTE As Implemented, Part 2: Mitigation Case Studies](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.md "MTE As Implemented, Part 2: Mitigation Case Studies")

## Read next (later posts that cite this one)

- [🟢 247 A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?](../../posts/2026/247-2026-01-pixel-0-click-part-3.md "A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?")

<details><summary>Sections of the original post</summary>

- Introduction
- Disclaimer
- 1 On a team member's device, a single MTE detection of a use-after-free bug happened last week. This resulted in a crash that wasn't noticed at the time, but which we later found when looking through the saved crash reports on their device. Because the alloc and free stacktraces of the allocation were recorded, we were able to quickly figure out the bug and report it to the application developers - the bug in this case was caused by user gesture input, and doesn't really have security impact, but it already illustrates some of the advantages of MTE.
- 2 Except for se (secure element), bluetooth, nfc, and the system server, due to these system apps explicitly setting their individual system properties to 'off' in the Pixel system image.
- 3 Enabling MTE in Chrome requires setting multiple command line flags, which on a non-rooted Android device requires configuring Chrome to load the command line flags from a file in /data/local/tmp. This is potentially unsafe, so we'd not suggest doing this, but if you'd like to experiment on a test device or for fuzzing, the following commands will allow you to run Chrome with MTE enabled:
- Having run these commands, we need to configure Chrome to read the command line file; this can be done by opening Chrome, browsing to chrome://flags#enable-command-line-on-non-rooted-devices, and setting the highlighted flag to "Enabled".Note that unfortunately this only applies to webpages viewed using the Chrome app, and not to other Chromium-based browsers or non-browser apps that use the Chromium based Android WebView to implement their rendering.

</details>

## External references cited

**Blog post / write-up**

- [Pixel 8 / Pixel 8 Pro](https://blog.google/products/pixel/google-pixel-8-pro/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.md) · [Next post →](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.md)
