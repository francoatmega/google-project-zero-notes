# Blasting Past Webp

> **Blasting Past WebP (BLASTPASS)**

| Campo | Valor |
|---|---|
| Nº | 232 |
| Data | 2025-03-26 |
| Autor | Ian Beer |
| Tamanho | ~9863 palavras (~43 min de leitura) |
| Tags | `iOS`, `iMessage`, `WebP`, `NSO`, `ITW` |
| Link | https://projectzero.google/2025/03/blasting-past-webp.html |

## Resumo

Análise do exploit zero-click BLASTPASS da NSO: bug no decodificador WebP (Huffman) entregue via PassKit/iMessage e como contornava o BlastDoor.

## Tópicos para estudar

- [ ] WebP lossless e tabelas de Huffman
- [ ] PassKit como vetor
- [ ] BlastDoor bypass

<details><summary>Seções do post original</summary>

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Exploit techniques that abuse tagged pointers](http://www.phrack.org/issues/69/9.html)

**Talk / Slides / Vídeo**

- [Asia 24 Frielingsdorf YouShallNotPassAnalysing](https://i.blackhat.com/Asia-24/Asia-24-Frielingsdorf-YouShallNotPassAnalysing.pdf)
- [Heapple Pie presentation](https://www.synacktiv.com/ressources/Sthack_2018_Heapple_Pie.pdf)
- [Macos memory allocator libmalloc exploitation#52](https://www.slideshare.net/AngelBoy1/macos-memory-allocator-libmalloc-exploitation%2352)
- [2024 Offensivecon talk](https://www.youtube.com/watch?v=ZawX9I9MM6Y)

**Blog post / Write-up**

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


## Posts do Project Zero citados neste post

- [105 — Examining Pointer Authentication on the iPhone XS](../2019/105-2019-02-examining-pointer-authentication-on.md)
- [175 — A Look at iMessage in iOS 14](../2021/175-2021-01-a-look-at-imessage-in-ios-14.md)
- [189 — A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../2021/189-2021-12-a-deep-dive-into-nso-zero-click.md)
- [193 — FORCEDENTRY: Sandbox Escape](../2022/193-2022-03-forcedentry-sandbox-escape.md)
- [216 — An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit](../2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.md)

---
[⬅ Voltar ao índice](../../README.md)
