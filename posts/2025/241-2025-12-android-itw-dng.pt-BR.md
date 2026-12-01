# 241 · A look at an Android ITW DNG exploit

> **Exploit Android ITW via DNG**

🇺🇸 [Read in English](241-2025-12-android-itw-dng.md)

| | |
|---|---|
| **Data** | 2025-12-12 |
| **Autor** | Benoît Sevens, Google Threat Intelligence Group |
| **Tempo de leitura** | ~35 min (8045 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click) |
| **Palavras-chave** | `samsung`, `quram`, `dng`, `tiff`, `scudo`, `landfall` |
| **CVEs** | [CVE-2025-21042](https://www.cve.org/CVERecord?id=CVE-2025-21042) |
| **Post original** | https://projectzero.google/2025/12/android-itw-dng.html |

## Resumo

Análise de exploit ITW em arquivo DNG contra a biblioteca Quram da Samsung (spyware LANDFALL): bug, heap shaping com Scudo e fluxo de exploração.

## Checklist de estudo

- [ ] Formato DNG/TIFF
- [ ] Biblioteca Quram
- [ ] Alocador Scudo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 145 Exploit MMS parte 1: codec Qmage da Samsung](../../posts/2020/145-2020-07-mms-exploit-part-1-introduction-to-qmage.pt-BR.md "Exploit MMS parte 1: codec Qmage da Samsung")
- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")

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

## Referências externas citadas

**Blog post / write-up**

- [Landfall is new commercial grade android spyware](https://unit42.paloaltonetworks.com/landfall-is-new-commercial-grade-android-spyware/)
- [Behind the shield unmasking scudos defenses](https://www.synacktiv.com/en/publications/behind-the-shield-unmasking-scudos-defenses)
- [Reporting transparency](https://googleprojectzero.blogspot.com/p/reporting-transparency.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.pt-BR.md) · [Próximo post →](../../posts/2025/242-2025-12-thinking-outside-the-box.pt-BR.md)
