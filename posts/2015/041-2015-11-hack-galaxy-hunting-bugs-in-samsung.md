# 041 · Hack The Galaxy: Hunting Bugs in the Samsung Galaxy S6 Edge

🇧🇷 [Leia em português](041-2015-11-hack-galaxy-hunting-bugs-in-samsung.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-11-02 |
| **Author** | Natalie Silvanovich |
| **Reading time** | ~6 min (1315 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Media & image parsing](../../TOPICS.md#components-media), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug), [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing), [Code review / auditing](../../TOPICS.md#techniques-code-review) |
| **Keywords** | `samsung`, `galaxy-s6`, `oem`, `bug-bash` |
| **CVEs** | [CVE-2015-7888](https://www.cve.org/CVERecord?id=CVE-2015-7888), [CVE-2015-7889](https://www.cve.org/CVERecord?id=CVE-2015-7889), [CVE-2015-7890](https://www.cve.org/CVERecord?id=CVE-2015-7890), [CVE-2015-7891](https://www.cve.org/CVERecord?id=CVE-2015-7891), [CVE-2015-7892](https://www.cve.org/CVERecord?id=CVE-2015-7892), [CVE-2015-7893](https://www.cve.org/CVERecord?id=CVE-2015-7893), [CVE-2015-7895](https://www.cve.org/CVERecord?id=CVE-2015-7895), [CVE-2015-7898](https://www.cve.org/CVERecord?id=CVE-2015-7898) |
| **Original post** | https://projectzero.google/2015/11/hack-galaxy-hunting-bugs-in-samsung.html |

## Summary

Results of a one-week bug bash on an OEM device: 11 high-impact bugs in Samsung drivers, image parsers and apps, showing that OEM code is an important attack surface.

## Study checklist

- [ ] Attack surface of Android OEMs
- [ ] Drivers, codecs and privileged apps
- [ ] Team bug bash methodology

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. <sub>lab · beginner</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>

## External references cited

**Blog post / write-up**

- [Remote code execution as system user on samsung phones](https://www.nowsecure.com/blog/2015/06/16/remote-code-execution-as-system-user-on-samsung-phones/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.md) · [Next post →](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.md)
