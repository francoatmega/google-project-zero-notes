# 139 · TFW you-get-really-excited-you-patch-diffed-a-0day-used-in-the-wild-but-then-find-out-it-is-the-wrong-vuln

🇧🇷 [Leia em português](139-2020-04-tfw-you-get-really-excited-you-patch.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-04-02 |
| **Author** | Maddie Stone |
| **Reading time** | ~23 min (5360 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `win32k`, `windows-7`, `xxxnextwindow`, `root-cause-analysis` |
| **CVEs** | [CVE-2016-7255](https://www.cve.org/CVERecord?id=CVE-2016-7255), [CVE-2019-1362](https://www.cve.org/CVERecord?id=CVE-2019-1362), [CVE-2019-13720](https://www.cve.org/CVERecord?id=CVE-2019-13720), [CVE-2019-1433](https://www.cve.org/CVERecord?id=CVE-2019-1433), [CVE-2019-1458](https://www.cve.org/CVERecord?id=CVE-2019-1458), [CVE-2019-1468](https://www.cve.org/CVERecord?id=CVE-2019-1468) |
| **Original post** | https://projectzero.google/2020/04/tfw-you-get-really-excited-you-patch.html |

## Summary

Maddie Stone patch-diffs win32k for CVE-2019-1458 and discovers she found a different vulnerability; documents the process and root cause.

## Study checklist

- [ ] Patch diffing on Windows 7
- [ ] win32k xxxNextWindow
- [ ] Root cause analysis

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

## Read first

- [🔴 127 Bad Binder: Android In-The-Wild Exploit](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.md "Bad Binder: Android In-The-Wild Exploit")

<details><summary>Sections of the original post</summary>

- INTRODUCTION
- MY PROCESS
- PATCH DIFFING WINDOWS 7 WIN32K.SYS
- EXPLORING THE WRONG CHANGES
- NARROWING IT DOWN TO xxxNextWindow and xxxKeyEvent
- REVERSING THE VULNERABILITY
- RESOURCES
- TIMELINE
- CVE-2019-1458 CVE-2019-1433 ROOT CAUSE ANALYSIS
- OVERVIEW
- DETAILED WALK THROUGH
- ANALYZED SAMPLES
- OVERVIEW
- TRIGGERING xxxNextWindow
- FREEING THE QUEUE in xxxNextWindow
- USER-MODE CALLBACK in xxxMoveSwitchWndHilite
- USING THE FREED QUEUE
- WINDOWS 10
- FIXING THE VULNERABILITY
- zzzDestroyQueue Patch
- xxxKeyEvent (Windows 7)/EditionHandleAndPostKeyEvent (Windows 10) Patch
- CONCLUSION

</details>

## External references cited

**Talk / slides / video**

- [Maddie Stone Whatsup with WhatsApp A Detailed Walk Through of Reverse Engineering CVE 2019 3568](https://thecyberwire.com/stories/Maddie-Stone-Whatsup-with-WhatsApp-A-Detailed-Walk-Through-of-Reverse-Engineering-CVE-2019-3568.html)
- [Slides](https://github.com/maddiestone/ConPresentations/raw/master/Jailbreak2019.WhatsUpWithWhatsApp.pdf)
- [Mandt win32k slides](http://mista.nu/research/mandt-win32k-slides.pdf)
- [Slides](https://j00ru.vexillium.org/slides/2012/zeronights.pdf)
- [Kernel Attacks through User-Mode Callbacks](https://media.blackhat.com/bh-us-11/Mandt/BH_US_11_Mandt_win32k_WP.pdf)

**Blog post / write-up**

- [Cve 2019 1458 POC](https://github.com/piotrflorczyk/cve-2019-1458_POC)
- [One bit rule system analyzing cve 2016 7255 exploit wild](https://blog.trendmicro.com/trendlabs-security-intelligence/one-bit-rule-system-analyzing-cve-2016-7255-exploit-wild/)
- [Kernel exploitation r0 to r3 transitions via keusermodecallback](https://j00ru.vexillium.org/2010/09/kernel-exploitation-r0-to-r3-transitions-via-keusermodecallback/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.md) · [Next post →](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.md)
