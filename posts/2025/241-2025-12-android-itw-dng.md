# A look at an Android ITW DNG exploit

> **Exploit Android ITW via DNG**

| Campo | Valor |
|---|---|
| Nº | 241 |
| Data | 2025-12-12 |
| Autor | Benoît Sevens, Google Threat Intelligence Group |
| Tamanho | ~8045 palavras (~35 min de leitura) |
| Tags | `Android`, `Samsung`, `Quram`, `DNG`, `ITW` |
| Link | https://projectzero.google/2025/12/android-itw-dng.html |

## Resumo

Análise de exploit ITW em arquivo DNG contra a biblioteca Quram da Samsung (spyware LANDFALL): bug, heap shaping com Scudo e fluxo de exploração.

## Tópicos para estudar

- [ ] Formato DNG/TIFF
- [ ] Biblioteca Quram
- [ ] Alocador Scudo

<details><summary>Seções do post original</summary>

- Introduction
- Attack vector
- A curious image
- Some DNG format basics
- Quram
- Analysis setup
- The bug
- Exploit flow
- Heap shaping strategy
- Scudo
- Quram’s heap allocations
- Final heap layout
- The initial corruption
- Extending the primitives
- Crafting a bogus MapTable opcode
- Leaking interesting pointers
- Preparing the payload
- Triggering the JOP chain
- Payload
- Fix
- Mitigations
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Landfall is new commercial grade android spyware](https://unit42.paloaltonetworks.com/landfall-is-new-commercial-grade-android-spyware/)
- [Behind the shield unmasking scudos defenses](https://www.synacktiv.com/en/publications/behind-the-shield-unmasking-scudos-defenses)
- [Reporting transparency](https://googleprojectzero.blogspot.com/p/reporting-transparency.html)


## Posts do Project Zero citados neste post

- [145 — MMS Exploit Part 1: Introduction to the Samsung Qmage Codec and Remote Attack Surface](../2020/145-2020-07-mms-exploit-part-1-introduction-to-qmage.md)
- [189 — A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../2021/189-2021-12-a-deep-dive-into-nso-zero-click.md)

---
[⬅ Voltar ao índice](../../README.md)
