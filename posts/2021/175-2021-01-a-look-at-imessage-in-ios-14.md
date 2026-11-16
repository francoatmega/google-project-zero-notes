# A Look at iMessage in iOS 14

> **Um olhar no iMessage do iOS 14 (BlastDoor)**

| Campo | Valor |
|---|---|
| Nº | 175 |
| Data | 2021-01-28 |
| Autor | Samuel Groß |
| Tamanho | ~5327 palavras (~23 min de leitura) |
| Tags | `iOS`, `iMessage`, `sandbox`, `mitigações` |
| Link | https://projectzero.google/2021/01/a-look-at-imessage-in-ios-14.html |

## Resumo

Análise das novas defesas do iMessage no iOS 14: serviço BlastDoor sandboxed para parsing, re-randomização do shared cache e throttling exponencial contra ataques de força bruta.

## Tópicos para estudar

- [ ] BlastDoor e isolamento de parsing
- [ ] Reslide do dyld shared cache
- [ ] Throttling contra crash oracles
- [ ] ISA PAC no Objective-C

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [The Great iPwn](https://citizenlab.ca/2020/12/the-great-ipwn-journalists-hacked-with-suspected-nso-group-imessage-zero-click-exploit/)
- [Dyld shared cache](https://iphonedevwiki.net/index.php/Dyld_shared_cache)


## Posts do Project Zero citados neste post

- [113 — The Fully Remote Attack Surface of the iPhone](../2019/113-2019-08-the-fully-remote-attack-surface-of.md)
- [131 — Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641](../2020/131-2020-01-remote-iphone-exploitation-part-1.md)
- [132 — Remote iPhone Exploitation Part 2: Bringing Light into the Darkness -- a Remote ASLR Bypass](../2020/132-2020-01-remote-iphone-exploitation-part-2.md)

---
[⬅ Voltar ao índice](../../README.md)
