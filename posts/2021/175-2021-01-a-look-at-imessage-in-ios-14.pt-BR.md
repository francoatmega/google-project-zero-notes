# 175 · A Look at iMessage in iOS 14

> **Um olhar no iMessage do iOS 14 (BlastDoor)**

🇺🇸 [Read in English](175-2021-01-a-look-at-imessage-in-ios-14.md)

| | |
|---|---|
| **Data** | 2021-01-28 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~21 min (4926 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Técnicas** | [Design de sandbox](../../TOPICS.pt-BR.md#techniques-sandboxing) |
| **Palavras-chave** | `imessage`, `blastdoor`, `dyld-shared-cache`, `throttling`, `isa-pac` |
| **Post original** | https://projectzero.google/2021/01/a-look-at-imessage-in-ios-14.html |

## Resumo

Análise das novas defesas do iMessage no iOS 14: serviço BlastDoor sandboxed para parsing, re-randomização do shared cache e throttling exponencial contra ataques de força bruta.

## Checklist de estudo

- [ ] BlastDoor e isolamento de parsing
- [ ] Reslide do dyld shared cache
- [ ] Throttling contra crash oracles
- [ ] ISA PAC no Objective-C

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 113 Superfície de ataque totalmente remota do iPhone](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md "Superfície de ataque totalmente remota do iPhone")
- [🔴 131 iPhone remoto parte 1: CVE-2019-8641 via iMessage](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.pt-BR.md "iPhone remoto parte 1: CVE-2019-8641 via iMessage")
- [🔴 132 iPhone remoto parte 2: bypass remoto de ASLR](../../posts/2020/132-2020-01-remote-iphone-exploitation-part-2.pt-BR.md "iPhone remoto parte 2: bypass remoto de ASLR")

## Leia depois (posts posteriores que citam este)

- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")
- [🔴 232 Blasting Past WebP (BLASTPASS)](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md "Blasting Past WebP (BLASTPASS)")

<details><summary>Seções do post original</summary>

- Overview
- 1. The BlastDoor Service
- 2. Re-randomization of the Dyld Shared Cache Region
- 3. Exponential Throttling to Slow Down Brute Force Attacks
- The BlastDoor Service
- Sandboxing
- Crash Monitoring?
- Shared Cache Resliding
- Exponential Throttling
- (Upcoming?) ObjectiveC ISA PAC
- Conclusion
- Attachment 1: blastdoor.sb

</details>

## Referências externas citadas

**Blog post / write-up**

- [The Great iPwn](https://citizenlab.ca/2020/12/the-great-ipwn-journalists-hacked-with-suspected-nso-group-imessage-zero-click-exploit/)
- [Dyld shared cache](https://iphonedevwiki.net/index.php/Dyld_shared_cache)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.pt-BR.md) · [Próximo post →](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md)
