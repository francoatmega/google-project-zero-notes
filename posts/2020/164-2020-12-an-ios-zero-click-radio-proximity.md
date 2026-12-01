# 164 · An iOS zero-click radio proximity exploit odyssey

🇧🇷 [Leia em português](164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-12-01 |
| **Author** | Ian Beer |
| **Reading time** | ~130 min (29913 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel), [Wi-Fi & radio](../../TOPICS.md#components-wireless) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click), [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [PAC bypass](../../TOPICS.md#techniques-pac-bypass), [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `awdl`, `wifi`, `io80211`, `radio-proximity`, `wormable`, `implant` |
| **CVEs** | [CVE-2020-3843](https://www.cve.org/CVERecord?id=CVE-2020-3843), [CVE-2020-9906](https://www.cve.org/CVERecord?id=CVE-2020-9906) |
| **Original post** | https://projectzero.google/2020/12/an-ios-zero-click-radio-proximity.html |

## Summary

Ian Beer's monumental post (~30k words): a kernel memory corruption bug (IO80211AWDLPeer::parseAwdlSyncTreeTLV) reachable over the radio via AWDL, and the whole journey to a wormable, interaction-less kernel exploit on the iPhone 11 Pro.

## Study checklist

- [ ] AWDL (Apple Wireless Direct Link) and 802.11 frames
- [ ] Reverse engineering a kext with IDA
- [ ] Frame injection with custom hardware
- [ ] Remote kernel heap grooming
- [ ] Bypassing PAC/mitigations
- [ ] Demonstration implant

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) — C-based firmware patching framework for Broadcom Wi-Fi chips — hands-on with the firmware attacked in Over The Air. <sub>tool · advanced</sub>

## Read first

- [🔴 065 Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 1)](../../posts/2017/065-2017-04-over-air-exploiting-broadcoms-wi-fi.md "Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 1)")
- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")
- [🟡 117 Implant Teardown](../../posts/2019/117-2019-08-implant-teardown.md "Implant Teardown")
- [🟢 125 The story of Adobe Reader symbols](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.md "The story of Adobe Reader symbols")
- [🔴 126 KTRW: The journey to build a debuggable iPhone](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md "KTRW: The journey to build a debuggable iPhone")
- [🔴 147 MMS Exploit Part 3: Constructing the Memory Corruption Primitives](../../posts/2020/147-2020-07-mms-exploit-part-3-constructing-primitives.md "MMS Exploit Part 3: Constructing the Memory Corruption Primitives")
- [🔴 151 The core of Apple is PPL: Breaking the XNU kernel's kernel](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md "The core of Apple is PPL: Breaking the XNU kernel's kernel")
- [🔴 154 Exploiting Android Messengers with WebRTC: Part 2](../../posts/2020/154-2020-08-exploiting-android-messengers-part-2.md "Exploiting Android Messengers with WebRTC: Part 2")
- [🔴 160 Attacking the Qualcomm Adreno GPU](../../posts/2020/160-2020-09-attacking-qualcomm-adreno-gpu.md "Attacking the Qualcomm Adreno GPU")

<details><summary>Sections of the original post</summary>

- In this demo I remotely trigger an unauthenticated kernel memory corruption vulnerability which causes all iOS devices in radio-proximity to reboot, with no user interaction. Over the next 30'000 words I'll cover the entire process to go from this basic demo to successfully exploiting this vulnerability in order to run arbitrary code on any nearby iOS device and steal all the user data
- Introduction
- This tweet from @mdowd on May 27th 2020 mentioned a double free in BSS reachable via AWDL
- Vulnerability discovery
- IDA Pro's cross references window shows a large number of calls to memmove. A callsite in IO80211AWDLPeer::parseAwdlSyncTreeTLV is highlighted
- IO80211AWDLPeer::parseAwdlSyncTreeTLV
- __int64 __fastcall IO80211AWDLPeer::parseAwdlSyncTreeTLV(__int64 this, __int64 buf)
- {
- const void *v3; // x20
- _DWORD *v4; // x21
- int v5; // w8
- unsigned __int16 v6; // w25
- unsigned __int64 some_u16; // x24
- int v8; // w21
- __int64 v9; // x8
- __int64 v10; // x9
- unsigned __int8 *v11; // x21
- v3 = (const void *)(buf + 3);
- v4 = (_DWORD *)(this + 1203);
- v5 = *(_DWORD *)(this + 1203);
- if ( ((v5 + 1) & 0xFFFFu) <= 0xA )
- v6 = v5 + 1;
- else
- v6 = 10;
- some_u16 = *(unsigned __int16 *)(buf + 1) / 6uLL;

</details>

## External references cited

**Paper / PDF**

- [Thomas Dullien's weird machines paper](https://ieeexplore.ieee.org/document/8226852)
- [One Billion Apples’ Secret Sauce: Recipe for the Apple Wireless Direct Link Ad hoc Protocol](https://arxiv.org/pdf/1808.03156.pdf)
- [A Billion Open Interfaces for Eve and Mallory: MitM, DoS, and Tracking Attacks on iOS and macOS Through Apple Wireless D](https://www.usenix.org/system/files/sec19fall_stute_prepub.pdf)
- [Freescale KL26](https://www.nxp.com/docs/en/data-sheet/KL26P121M48SF4.pdf)
- [Platform_profile sandbox](http://newosxbook.com/files/HITSB.pdf)
- [Microsoft, who published a detailed analysis of the tradeoffs](https://github.com/microsoft/MSRC-Security-Research/blob/master/papers/2020/Security%20analysis%20of%20memory%20tagging.pdf)

**Talk / slides / video**

- [1YcBqgccBcdn5 v80OX8NTYdu qRmrwfejlEx6eq 4E](https://docs.google.com/presentation/d/1YcBqgccBcdn5-v80OX8NTYdu_-qRmrwfejlEx6eq-4E/edit#slide=id.g7dd52a5bec_0_842)
- [Eu 19 Wang Thinking Outside The JIT Compiler Understanding And Bypassing StructureID Randomization With Generic And Old School Methods](https://i.blackhat.com/eu-19/Thursday/eu-19-Wang-Thinking-Outside-The-JIT-Compiler-Understanding-And-Bypassing-StructureID-Randomization-With-Generic-And-Old-School-Methods.pdf)
- [McCall Bougacha arm64e](https://llvm.org/devmtg/2019-10/slides/McCall-Bougacha-arm64e.pdf)

**Blog post / write-up**

- [Make a Cantenna](https://www.wikihow.com/Make-a-Cantenna)
- [This Vice article from 2018](https://www.vice.com/en_us/article/8xdayg/iphone-zero-days-inside-azimuth-security)
- [The prototype dev fused iphones that hackers use to research apple zero days](https://www.vice.com/en/article/gyakgw/the-prototype-dev-fused-iphones-that-hackers-use-to-research-apple-zero-days)
- [Action frames](https://mrncciew.com/2014/10/09/802-11-mgmt-action-frames/)
- [Why the 802 11k and neighbor report are important](https://blogs.cisco.com/networking/why-the-802-11k-and-neighbor-report-are-important)
- [Au dwarf debug format](https://developer.ibm.com/technologies/systems/articles/au-dwarf-debug-format/)
- [The mbuf API is the stuff of nightmares](https://securitylab.github.com/research/apple-xnu-icmp-error-CVE-2018-4407)
- [Raspberry Pi 4B](https://www.raspberrypi.org/products/raspberry-pi-4-model-b/)
- [An overview of macos kernel debugging](https://blog.quarkslab.com/an-overview-of-macos-kernel-debugging.html)
- [DTrace](http://dtrace.org/blogs/about/)
- [Why do 802 11 acknowledgement frames have no source mac](https://stackoverflow.com/questions/37040303/why-do-802-11-acknowledgement-frames-have-no-source-mac)
- [Pthread cond timedwait](https://pubs.opengroup.org/onlinepubs/009695399/functions/pthread_cond_timedwait.html)
- [Armv8 a architecture 2016 additions](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/armv8-a-architecture-2016-additions)
- [Safe unlinking in the kernel pool](https://msrc-blog.microsoft.com/2009/05/26/safe-unlinking-in-the-kernel-pool/)
- [Ble advertising primer](https://www.argenox.com/library/bluetooth-low-energy/ble-advertising-primer/)
- [Can have some fun consequences if you live in a country with localized mobile phone numbers](https://hexway.io/research/apple-bleee/)
- [AppleScript in this StackOverflow answer](https://apple.stackexchange.com/questions/61632/script-to-create-iphone-contacts)
- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/163-2020-11-oops-i-missed-it-again.md) · [Next post →](../../posts/2020/165-2020-12-an-ios-hacker-tries-android.md)
