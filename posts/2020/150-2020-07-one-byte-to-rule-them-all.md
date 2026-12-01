# 150 · One Byte to rule them all

🇧🇷 [Leia em português](150-2020-07-one-byte-to-rule-them-all.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-07-30 |
| **Author** | Brandon Azad |
| **Reading time** | ~38 min (8708 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw), [PAC bypass](../../TOPICS.md#techniques-pac-bypass), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `vm-map-copy`, `physical-mapping`, `pan`, `ppl` |
| **CVEs** | [CVE-2020-3837](https://www.cve.org/CVERecord?id=CVE-2020-3837) |
| **Original post** | https://projectzero.google/2020/07/one-byte-to-rule-them-all.html |

## Summary

An iOS kernel exploitation technique that bypasses recent mitigations: corrupting one byte in vm_map_copy to get a physical mapping and R/W, discussing PAN and PPL.

## Study checklist

- [ ] vm_map_copy as a target structure
- [ ] Physical mapping primitive
- [ ] PAN and PPL

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>

## Read first

- [🔴 093 Deja-XNU](../../posts/2018/093-2018-10-deja-xnu.md "Deja-XNU")
- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")
- [🔴 109 Splitting atoms in XNU](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.md "Splitting atoms in XNU")
- [🔴 126 KTRW: The journey to build a debuggable iPhone](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md "KTRW: The journey to build a debuggable iPhone")
- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")

## Read next (later posts that cite this one)

- [🔴 151 The core of Apple is PPL: Breaking the XNU kernel's kernel](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md "The core of Apple is PPL: Breaking the XNU kernel's kernel")
- [🟢 163 Oops, I missed it again!](../../posts/2020/163-2020-11-oops-i-missed-it-again.md "Oops, I missed it again!")

<details><summary>Sections of the original post</summary>

- I - The Fellowship of the Wiring
- A struct of power
- An old friend
- Leaving the Shire
- A short cut to PAN
- At the sign of the panicking POC
- The road to DRAM's guard
- The voice of PPL
- The palantír
- The back gate is closed
- The taming of sysctl
- III - The Return of the Copyout
- The battle of pmap fields
- The fires of stack doom
- Homeward bound
- The mitigating of the Shire
- "Appendix A": Annals of the exploits
- "Appendix B": Conclusions
- Indices

</details>

## External references cited

**Paper / PDF**

- [IOS kernel exploitation archaeology](https://census-labs.com/media/iOS-kernel-exploitation-archaeology.pdf)
- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)

**Talk / slides / video**

- [D1T2 Mark Dowd & Tarjei Mandt iOS6 Security](https://conference.hitb.org/hitbsecconf2012kul/materials/D1T2%20-%20Mark%20Dowd%20&%20Tarjei%20Mandt%20-%20iOS6%20Security.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)
- [Attacking the XNU Kernel in El Capitan](https://www.blackhat.com/docs/eu-15/materials/eu-15-Todesco-Attacking-The-XNU-Kernal-In-El-Capitain.pdf)
- [Shooting the OS X El Capitan Kernel Like a Sniper](https://recon.cx/2016/resources/slides/RECON-0xA-Shooting_the_OSX_El_Capitan_Kernel_Like_A_Sniper_Chen_He.pdf)
- [D2 Stefan Esser iOS 10 Kernel Heap Revisited](http://gsec.hitb.org/materials/sg2016/D2%20-%20Stefan%20Esser%20-%20iOS%2010%20Kernel%20Heap%20Revisited.pdf)
- [Us 19 Krstic Behind The Scenes Of IOS And Mas Security](https://i.blackhat.com/USA-19/Thursday/us-19-Krstic-Behind-The-Scenes-Of-IOS-And-Mas-Security.pdf)

**Blog post / write-up**

- [From USR to SVC: Dissecting the 'evasi0n' Kernel Exploit](http://blog.azimuthsecurity.com/2013/02/from-usr-to-svc-dissecting-evasi0n.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.md) · [Next post →](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md)
