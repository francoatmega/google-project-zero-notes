# 232 · Blasting Past Webp

> **Blasting Past WebP (BLASTPASS)**

🇺🇸 [Read in English](232-2025-03-blasting-past-webp.md)

| | |
|---|---|
| **Data** | 2025-03-26 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~43 min (9835 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `blastpass`, `nso`, `webp`, `huffman`, `passkit`, `blastdoor` |
| **CVEs** | [CVE-2023-41061](https://www.cve.org/CVERecord?id=CVE-2023-41061), [CVE-2023-41064](https://www.cve.org/CVERecord?id=CVE-2023-41064), [CVE-2023-4863](https://www.cve.org/CVERecord?id=CVE-2023-4863) |
| **Post original** | https://projectzero.google/2025/03/blasting-past-webp.html |

## Resumo

Análise do exploit zero-click BLASTPASS da NSO: bug no decodificador WebP (Huffman) entregue via PassKit/iMessage e como contornava o BlastDoor.

## Checklist de estudo

- [ ] WebP lossless e tabelas de Huffman
- [ ] PassKit como vetor
- [ ] BlastDoor bypass

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 105 Examinando Pointer Authentication no iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md "Examinando Pointer Authentication no iPhone XS")
- [🟡 175 Um olhar no iMessage do iOS 14 (BlastDoor)](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.pt-BR.md "Um olhar no iMessage do iOS 14 (BlastDoor)")
- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")
- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")
- [🔴 216 Exploit ITW iOS: WebContent → processo GPU](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.pt-BR.md "Exploit ITW iOS: WebContent → processo GPU")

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

## Referências externas citadas

**Paper / PDF**

- [Exploit techniques that abuse tagged pointers](http://www.phrack.org/issues/69/9.html)

**Talk / slides / vídeo**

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
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/231-2025-01-windows-exploitation-tricks-trapping.pt-BR.md) · [Próximo post →](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md)
