# 078 · Using Binary Diffing to Discover Windows Kernel Memory Disclosure Bugs

🇧🇷 [Leia em português](078-2017-10-using-binary-diffing-to-discover.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-10-05 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~10 min (2371 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory), [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis), [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `win32k`, `binary-diffing`, `memset` |
| **CVEs** | [CVE-2017-8680](https://www.cve.org/CVERecord?id=CVE-2017-8680), [CVE-2017-8684](https://www.cve.org/CVERecord?id=CVE-2017-8684), [CVE-2017-8685](https://www.cve.org/CVERecord?id=CVE-2017-8685) |
| **Original post** | https://projectzero.google/2017/10/using-binary-diffing-to-discover.html |

## Summary

Uses build diffing (e.g. memsets added in patches) to find uninitialized memory disclosure bugs in win32k, including unpatched variants.

## Study checklist

- [ ] Patch diffing
- [ ] Uninitialized kernel memory
- [ ] Variant analysis from patches

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>

<details><summary>Sections of the original post</summary>

- Chasing memset calls
- win32k!NtGdiGetFontResourceInfoInternalW (CVE-2017-8684)
- win32k!NtGdiEngCreatePalette (CVE-2017-8685)
- Conclusions
- References

</details>

## External references cited

**Paper / PDF**

- [Isec 2012 beist slides](https://beistlab.files.wordpress.com/2012/10/isec_2012_beist_slides.pdf)

**Talk / slides / video**

- [BHUSA09 Oh DiffingBinaries SLIDES](http://www.blackhat.com/presentations/bh-usa-09/OH/BHUSA09-Oh-DiffingBinaries-SLIDES.pdf)
- [Ht t10 bruh do you even diff diffing microsoft patches to find vulnerabilities](https://www.rsaconference.com/writable/presentations/file_upload/ht-t10-bruh_-do-you-even-diff-diffing-microsoft-patches-to-find-vulnerabilities.pdf)
- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/077-2017-10-over-air-vol-2-pt-2-exploiting-wi-fi.md) · [Next post →](../../posts/2017/079-2017-10-over-air-vol-2-pt-3-exploiting-wi-fi.md)
