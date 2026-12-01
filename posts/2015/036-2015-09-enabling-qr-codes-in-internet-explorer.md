# 036 · Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure

🇧🇷 [Leia em português](036-2015-09-enabling-qr-codes-in-internet-explorer.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-09-14 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~22 min (5171 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows), [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Fonts](../../TOPICS.md#components-fonts), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [Uninitialized memory](../../TOPICS.md#bug_classes-uninitialized-memory), [Information leak](../../TOPICS.md#bug_classes-info-leak) |
| **Techniques** | [ASLR bypass](../../TOPICS.md#techniques-aslr-bypass) |
| **Keywords** | `type1`, `charstrings`, `internet-explorer`, `glyphs` |
| **CVEs** | [CVE-2015-0089](https://www.cve.org/CVERecord?id=CVE-2015-0089), [CVE-2015-0090](https://www.cve.org/CVERecord?id=CVE-2015-0090), [CVE-2015-0093](https://www.cve.org/CVERecord?id=CVE-2015-0093), [CVE-2015-1670](https://www.cve.org/CVERecord?id=CVE-2015-1670), [CVE-2015-2619](https://www.cve.org/CVERecord?id=CVE-2015-2619), [CVE-2015-3049](https://www.cve.org/CVERecord?id=CVE-2015-3049), [CVE-2015-3052](https://www.cve.org/CVERecord?id=CVE-2015-3052) |
| **Original post** | https://projectzero.google/2015/09/enabling-qr-codes-in-internet-explorer.html |

## Summary

Jurczyk exploits a transient-array bug in the Type 1 interpreter to leak memory and draw the leaked bits as glyphs (a bit matrix, like a QR code), reading IE memory via JavaScript.

## Study checklist

- [ ] Uninitialized/transient arrays in Charstrings
- [ ] Exfiltrating bits by rendering glyphs
- [ ] Reading process memory through the DOM
- [ ] Cross-platform info leak

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. <sub>reading · intermediate</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>

## Read first

- [🟡 029 One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #1: Introducing the BLEND vulnerability")
- [🔴 031 One font vulnerability to rule them all #3: Windows 8.1 32-bit sandbox escape exploitation](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #3: Windows 8.1 32-bit sandbox escape exploitation")
- [🔴 034 One font vulnerability to rule them all #4: Windows 8.1 64-bit sandbox escape exploitation](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.md "One font vulnerability to rule them all #4: Windows 8.1 64-bit sandbox escape exploitation")

## Read next (later posts that cite this one)

- [🟡 067 Notes on Windows Uniscribe Fuzzing](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.md "Notes on Windows Uniscribe Fuzzing")

<details><summary>Sections of the original post</summary>

- Transient arrays and the vulnerability
- Building the exploit font
- Extracting bits off 32-bit values
- Drawing the bit matrix
- Example results
- Disclosing Internet Explorer’s memory to Javascript
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Chrome 37 beta directwrite on windows](http://blog.chromium.org/2014/07/chrome-37-beta-directwrite-on-windows.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md) · [Next post →](../../posts/2015/037-2015-09-stagefrightened.md)
