# 232 · Blasting Past Webp

🇧🇷 [Leia em português](232-2025-03-blasting-past-webp.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-03-26 |
| **Author** | Ian Beer |
| **Reading time** | ~43 min (9835 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Messaging & video calls](../../TOPICS.md#components-messaging), [Media & image parsing](../../TOPICS.md#components-media), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Zero-click / remote](../../TOPICS.md#techniques-zero-click), [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `blastpass`, `nso`, `webp`, `huffman`, `passkit`, `blastdoor` |
| **CVEs** | [CVE-2023-41061](https://www.cve.org/CVERecord?id=CVE-2023-41061), [CVE-2023-41064](https://www.cve.org/CVERecord?id=CVE-2023-41064), [CVE-2023-4863](https://www.cve.org/CVERecord?id=CVE-2023-4863) |
| **Original post** | https://projectzero.google/2025/03/blasting-past-webp.html |

## Summary

Analysis of NSO's BLASTPASS zero-click exploit: a bug in the WebP decoder (Huffman) delivered via PassKit/iMessage and how it bypassed BlastDoor.

## Study checklist

- [ ] WebP lossless and Huffman tables
- [ ] PassKit as a vector
- [ ] BlastDoor bypass

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

## Read first

- [🔴 105 Examining Pointer Authentication on the iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.md "Examining Pointer Authentication on the iPhone XS")
- [🟡 175 A Look at iMessage in iOS 14](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.md "A Look at iMessage in iOS 14")
- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")
- [🔴 193 FORCEDENTRY: Sandbox Escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.md "FORCEDENTRY: Sandbox Escape")
- [🔴 216 An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.md "An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit")

<details><summary>Sections of the original post</summary>

- Setting the scene
- WebP
- Déjà vu?
- Transformation
- What's in a pass?
- Blastdoor
- What's in a WebP?
- unbplisting
- Switching Views
- Instrumentation
- Thinking dynamically
- libmalloc
- The groom
- Puzzling pieces
- 1) Alpha blending:
- 2) This is an object:
- Cores and Foundations
- X steps forwards, Y steps back
- Special Delivery
- Caveat I: Mysterious Pointers
- Stepping back
- Caveat II: ASLR
- Caveat III: Pointer Authentication
- Callback-Oriented Programming
- Similarities

</details>

## External references cited

**Paper / PDF**

- [Exploit techniques that abuse tagged pointers](http://www.phrack.org/issues/69/9.html)

**Talk / slides / video**

- [Asia 24 Frielingsdorf YouShallNotPassAnalysing](https://i.blackhat.com/Asia-24/Asia-24-Frielingsdorf-YouShallNotPassAnalysing.pdf)
- [Heapple Pie presentation](https://www.synacktiv.com/ressources/Sthack_2018_Heapple_Pie.pdf)
- [Macos memory allocator libmalloc exploitation#52](https://www.slideshare.net/AngelBoy1/macos-memory-allocator-libmalloc-exploitation%2352)
- [2024 Offensivecon talk](https://www.youtube.com/watch?v=ZawX9I9MM6Y)

**Blog post / write-up**

- [Citizen Lab published a blog post](https://citizenlab.ca/2023/09/blastpass-nso-group-iphone-zero-click-zero-day-exploit-captured-in-the-wild/)
- [The webp 0day](https://blog.isosceles.com/the-webp-0day/)
- [Exploiting the libwebp vulnerability part 1](https://www.darknavy.org/blog/exploiting_the_libwebp_vulnerability_part_1/)
- [Exploiting the libwebp vulnerability part 2](https://www.darknavy.org/blog/exploiting_the_libwebp_vulnerability_part_2/)
- [As DarkNavy point out](https://www.darknavy.org/blog/exploiting_the_libwebp_vulnerability_part_1/%23how-to-control-the-data-to-write)
- [Webp lossless bitstream specification](https://developers.google.com/speed/webp/docs/webp_lossless_bitstream_specification)
- [Toll-free bridged](https://ridiculousfish.com/blog/posts/bridge.html)
- [Objc class isa](https://alwaysprocessing.blog/2023/01/19/objc-class-isa)
- [Clipping wings our analysis of a pegasus spyware sample](https://iverify.io/post/clipping-wings-our-analysis-of-a-pegasus-spyware-sample)
- [Nso groups pegasus spyware returns in 2022](https://citizenlab.ca/2023/04/nso-groups-pegasus-spyware-returns-in-2022/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/231-2025-01-windows-exploitation-tricks-trapping.md) · [Next post →](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md)
