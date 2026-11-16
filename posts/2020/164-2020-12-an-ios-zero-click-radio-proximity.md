# An iOS zero-click radio proximity exploit odyssey

> **Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)**

| Campo | Valor |
|---|---|
| Nº | 164 |
| Data | 2020-12-01 |
| Autor | Ian Beer |
| Tamanho | ~30215 palavras (~131 min de leitura) |
| Tags | `iOS`, `AWDL`, `Wi-Fi`, `zero-click`, `kernel` |
| Link | https://projectzero.google/2020/12/an-ios-zero-click-radio-proximity.html |

## Resumo

Post monumental (~30k palavras) de Ian Beer: bug de memory corruption no kernel (IO80211AWDLPeer::parseAwdlSyncTreeTLV) alcançável via AWDL por rádio, e todo o processo até exploit wormable de kernel sem interação no iPhone 11 Pro.

## Tópicos para estudar

- [ ] AWDL (Apple Wireless Direct Link) e frames 802.11
- [ ] Reverse engineering de kext com IDA
- [ ] Injeção de frames com hardware próprio
- [ ] Heap grooming remoto no kernel
- [ ] Bypass de PAC/mitigações
- [ ] Implante demonstrativo

<details><summary>Seções do post original</summary>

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Thomas Dullien's weird machines paper](https://ieeexplore.ieee.org/document/8226852)
- [One Billion Apples’ Secret Sauce: Recipe for the Apple Wireless Direct Link Ad hoc Protocol](https://arxiv.org/pdf/1808.03156.pdf)
- [A Billion Open Interfaces for Eve and Mallory: MitM, DoS, and Tracking Attacks on iOS and macOS Through Apple Wireless D](https://www.usenix.org/system/files/sec19fall_stute_prepub.pdf)
- [Freescale KL26](https://www.nxp.com/docs/en/data-sheet/KL26P121M48SF4.pdf)
- [Platform_profile sandbox](http://newosxbook.com/files/HITSB.pdf)
- [Microsoft, who published a detailed analysis of the tradeoffs](https://github.com/microsoft/MSRC-Security-Research/blob/master/papers/2020/Security%20analysis%20of%20memory%20tagging.pdf)

**Talk / Slides / Vídeo**

- [1YcBqgccBcdn5 v80OX8NTYdu qRmrwfejlEx6eq 4E](https://docs.google.com/presentation/d/1YcBqgccBcdn5-v80OX8NTYdu_-qRmrwfejlEx6eq-4E/edit#slide=id.g7dd52a5bec_0_842)
- [Eu 19 Wang Thinking Outside The JIT Compiler Understanding And Bypassing StructureID Randomization With Generic And Old School Methods](https://i.blackhat.com/eu-19/Thursday/eu-19-Wang-Thinking-Outside-The-JIT-Compiler-Understanding-And-Bypassing-StructureID-Randomization-With-Generic-And-Old-School-Methods.pdf)
- [McCall Bougacha arm64e](https://llvm.org/devmtg/2019-10/slides/McCall-Bougacha-arm64e.pdf)

**Blog post / Write-up**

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


## Posts do Project Zero citados neste post

- [065 — Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 1)](../2017/065-2017-04-over-air-exploiting-broadcoms-wi-fi.md)
- [105 — Examining Pointer Authentication on the iPhone XS](../2019/105-2019-02-examining-pointer-authentication-on.md)
- [117 — Implant Teardown](../2019/117-2019-08-implant-teardown.md)
- [125 — The story of Adobe Reader symbols](../2019/125-2019-10-the-story-of-adobe-reader-symbols.md)
- [126 — KTRW: The journey to build a debuggable iPhone](../2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md)
- [147 — MMS Exploit Part 3: Constructing the Memory Corruption Primitives](147-2020-07-mms-exploit-part-3-constructing-primitives.md)
- [151 — The core of Apple is PPL: Breaking the XNU kernel's kernel](151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md)
- [154 — Exploiting Android Messengers with WebRTC: Part 2](154-2020-08-exploiting-android-messengers-part-2.md)
- [160 — Attacking the Qualcomm Adreno GPU](160-2020-09-attacking-qualcomm-adreno-gpu.md)

---
[⬅ Voltar ao índice](../../README.md)
