# 052 · A year of Windows kernel font fuzzing #1: the results

🇧🇷 [Leia em português](052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md)

| | |
|---|---|
| **Date** | 2016-06-27 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~14 min (3301 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Fonts](../../TOPICS.md#components-fonts) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `win32k`, `truetype`, `opentype`, `hackingteam`, `bug-collision` |
| **CVEs** | [CVE-2015-2387](https://www.cve.org/CVERecord?id=CVE-2015-2387), [CVE-2015-2426](https://www.cve.org/CVERecord?id=CVE-2015-2426), [CVE-2015-2455](https://www.cve.org/CVERecord?id=CVE-2015-2455) |
| **Series** | [A year of Windows kernel font fuzzing](../../README.md#series-windows-font-fuzzing) — part 1 of 2 · [next part](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md) → |
| **Original post** | https://projectzero.google/2016/06/a-year-of-windows-kernel-font-fuzzing-1_27.html |

## Summary

Overview of the at-scale fuzzing effort against TrueType/OpenType in the Windows kernel: 16 vulnerabilities, plus collisions with a HackingTeam 0-day and a pwn2own bug.

## Study checklist

- [ ] Font rasterisation in the kernel (win32k)
- [ ] Fuzzing at scale
- [ ] Bug collisions with real attackers

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/BrokenType](https://github.com/googleprojectzero/BrokenType) — TrueType/OpenType font fuzzing toolset (archived).

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")

## Read next (later posts that cite this one)

- [🟡 054 A year of Windows kernel font fuzzing #2: the techniques](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md "A year of Windows kernel font fuzzing #2: the techniques")
- [🟡 067 Notes on Windows Uniscribe Fuzzing](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.md "Notes on Windows Uniscribe Fuzzing")

<details><summary>Sections of the original post</summary>

- Background
- Addressing the font software security posture problem
- Results
- Collisions
- The HackingTeam 0-day bug collision
- The pwn2own bug collision
- Closing thoughts

</details>

## External references cited

**Talk / slides / video**

- [This Time Font hunt you down in 4 bytes](http://www.slideshare.net/PeterHlavaty/windows-kernel-exploitation-this-time-font-hunt-you-down-in-4-bytes)

**Blog post / write-up**

- [Hacking team part5 atmfd 0day 2](http://blogs.360.cn/blog/hacking-team-part5-atmfd-0day-2/)
- [Exploiting cve 2015 2426 and how i ported it to a recent windows 8.1 64 bit](https://www.nccgroup.trust/uk/about-us/newsroom-and-events/blogs/2015/september/exploiting-cve-2015-2426-and-how-i-ported-it-to-a-recent-windows-8.1-64-bit/)
- [ZDI-15-388 advisory](http://zerodayinitiative.com/advisories/ZDI-15-388/)
- [CVE-2015-2387](http://blog.trendmicro.com/trendlabs-security-intelligence/a-look-at-the-open-type-font-manager-vulnerability-from-the-hacking-team-leak/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.md) · [Next post →](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.md)
