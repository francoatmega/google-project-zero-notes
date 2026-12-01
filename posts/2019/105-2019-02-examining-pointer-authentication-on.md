# 105 · Examining Pointer Authentication on the iPhone XS

🇧🇷 [Leia em português](105-2019-02-examining-pointer-authentication-on.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-02-01 |
| **Author** | Brandon Azad |
| **Reading time** | ~43 min (9905 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [PAC bypass](../../TOPICS.md#techniques-pac-bypass), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `pac`, `armv8.3`, `a12`, `signing-gadgets`, `jop` |
| **Original post** | https://projectzero.google/2019/02/examining-pointer-authentication-on.html |

## Summary

Analysis of Apple's PAC implementation on the A12 and a technique that, given kernel R/W, forges PAC signatures for the A keys and executes code via JOP.

## Study checklist

- [ ] ARMv8.3 Pointer Authentication
- [ ] Signing gadgets and their weaknesses
- [ ] Where PAC keys are configured
- [ ] Forging PACs from kernel R/W

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. <sub>course · beginner</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

## Read next (later posts that cite this one)

- [🔴 109 Splitting atoms in XNU](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.md "Splitting atoms in XNU")
- [🔴 121 In-the-wild iOS Exploit Chain 4](../../posts/2019/121-2019-08-in-wild-ios-exploit-chain-4.md "In-the-wild iOS Exploit Chain 4")
- [🟡 128 SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md "SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4")
- [🔴 133 Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md "Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution")
- [🟡 142 A survey of recent iOS kernel exploits](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.md "A survey of recent iOS kernel exploits")
- [🔴 150 One Byte to rule them all](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md "One Byte to rule them all")
- [🔴 158 JITSploitation III: Subverting Control Flow](../../posts/2020/158-2020-09-jitsploitation-three.md "JITSploitation III: Subverting Control Flow")
- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")
- [🔴 232 Blasting Past Webp](../../posts/2025/232-2025-03-blasting-past-webp.md "Blasting Past Webp")

<details><summary>Sections of the original post</summary>

- ARMv8.3-A Pointer Authentication
- A known limitation: signing gadgets
- Weaknesses against kernel attackers
- Reading PAC keys from kernel memory
- Cross-EL PAC forgeries
- Cross-key PAC forgeries
- Finding an entry point for kernel code execution
- Analyzing PAC on the A12
- Finding where PAC keys are set
- Observing runtime behavior
- Bypass attempts
- Implementation theories
- PAC EL-impersonation
- PAC-enable bits in SCTLR_EL1
- The (non-)existence of signing gadgets
- The fourth weakness
- A complete A-key forgery strategy for 16C50
- Stage 1: PACIZA-forgery
- Stage 2: PACIA/PACDA forgery
- Timeline
- Apple's fix
- Brute-force strategies
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)
- [ARM A64 Instruction Set Architecture](https://static.docs.arm.com/ddi0596/a/DDI_0596_ARM_a64_instruction_set_architecture.pdf)

**Talk / slides / video**

- [Mark Rutland's slides](https://events.static.linuxfound.org/sites/events/files/slides/slides_23.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.md) · [Next post →](../../posts/2019/106-2019-02-the-curious-case-of-convexity-confusion.md)
