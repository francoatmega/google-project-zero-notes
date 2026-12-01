# 117 · Implant Teardown

🇧🇷 [Leia em português](117-2019-08-implant-teardown.pt-BR.md)

| | |
|---|---|
| **Date** | 2019-08-29 |
| **Author** | Ian Beer |
| **Reading time** | ~14 min (3121 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `implant`, `malware`, `exfiltration`, `keychain` |
| **Series** | [In-the-wild iOS exploit chains (2019)](../../README.md#series-ios-itw-2019) — part 2 of 8 · ← [previous part](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.md) · [next part](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.md) → |
| **Original post** | https://projectzero.google/2019/08/implant-teardown.html |

## Summary

Reverse engineering of the implant installed by the ITW iOS chains: it runs as root and exfiltrates messages (WhatsApp, Telegram, iMessage), location and keychain, with no persistence.

## Study checklist

- [ ] Implant structure and command loop
- [ ] Exfiltrating app data
- [ ] Impact and lack of indicators

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟢 116 A very deep dive into iOS Exploit chains found in the wild](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.md "A very deep dive into iOS Exploit chains found in the wild")

## Read next (later posts that cite this one)

- [🔴 126 KTRW: The journey to build a debuggable iPhone](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md "KTRW: The journey to build a debuggable iPhone")
- [🔴 164 An iOS zero-click radio proximity exploit odyssey](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md "An iOS zero-click radio proximity exploit odyssey")

<details><summary>Sections of the original post</summary>

- Posted by Ian Beer, Project Zero
- Whatsapp
- Telegram
- iMessage
- Gmail
- Reversing
- Structure
- The command loop
- App contents
- Impact

</details>

## External references cited

**Blog post / write-up**

- [Get iphone location in ios without preference location services set to on](https://stackoverflow.com/questions/25608339/get-iphone-location-in-ios-without-preference-location-services-set-to-on)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.md) · [Next post →](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.md)
