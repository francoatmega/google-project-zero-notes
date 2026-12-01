# 216 · An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit

> **Exploit ITW iOS: WebContent → processo GPU**

🇺🇸 [Read in English](216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.md)

| | |
|---|---|
| **Data** | 2023-10-13 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~55 min (12756 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `safari`, `webcontent`, `gpu-process`, `mach-messages`, `applem2scalercscdriver` |
| **CVEs** | [CVE-2023-28205](https://www.cve.org/CVERecord?id=CVE-2023-28205), [CVE-2023-28206](https://www.cve.org/CVERecord?id=CVE-2023-28206), [CVE-2023-32409](https://www.cve.org/CVERecord?id=CVE-2023-32409) |
| **Post original** | https://projectzero.google/2023/10/an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.html |

## Resumo

Ian Beer analisa estágio de exploit ITW que, a partir do renderer do Safari, ataca o GPU process e cria IPCs implementadas em JS para alcançar o kernel (AppleM2ScalerCSCDriver).

## Checklist de estudo

- [ ] Arquitetura de processos do Safari
- [ ] Mach messages e IPC customizados
- [ ] Pivot renderer → GPU process → kernel

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 133 iPhone remoto parte 3: da memory corruption ao JavaScript](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md "iPhone remoto parte 3: da memory corruption ao JavaScript")
- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")

## Leia depois (posts posteriores que citam este)

- [🔴 232 Blasting Past WebP (BLASTPASS)](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md "Blasting Past WebP (BLASTPASS)")

<details><summary>Seções do post original</summary>

- By Ian Beer
- Setting the stage
- Part I - Mysterious Messages
- Down the rabbit hole
- The path less trodden
- Finding a way
- Defining features
- A pattern appears
- A strange argument
- Buffer lifecycles
- Buffer origins
- mapAsync
- unmap
- Destination unknown?
- To the core...
- Groom 2
- Overflow 1
- IPC 1 - MapAsync
- IPC 2 - Unmap
- IPC 3 - DrawNativeImage
- IPC 4 - CreateCDM
- Over and over - arbitrary read
- Arbitrary read IPC 1 & 2: MapAsync/Unmap
- Arbitrary read IPC 3: SetCTM
- Arbitrary read IPC 4: FillRect

</details>

## Referências externas citadas

**Paper / PDF**

- [Very useful helper functions](http://www.phrack.org/issues/70/3.html#article)
- [Thomas Dullien's weird machines paper](https://ieeexplore.ieee.org/document/8226852)

**Talk / slides / vídeo**

- [Heapple Pie presentation](https://www.synacktiv.com/ressources/Sthack_2018_Heapple_Pie.pdf)

**Blog post / write-up**

- [Understanding apples binary property list format 281e6da00dbd](https://medium.com/@karaiskc/understanding-apples-binary-property-list-format-281e6da00dbd)
- [See no eval runtime code execution objc](https://codecolor.ist/2021/01/16/see-no-eval-runtime-code-execution-objc/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.pt-BR.md) · [Próximo post →](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.pt-BR.md)
