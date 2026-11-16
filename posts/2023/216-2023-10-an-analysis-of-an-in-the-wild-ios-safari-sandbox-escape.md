# An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit

> **Exploit ITW iOS: WebContent → processo GPU**

| Campo | Valor |
|---|---|
| Nº | 216 |
| Data | 2023-10-13 |
| Autor | Ian Beer |
| Tamanho | ~12868 palavras (~56 min de leitura) |
| Tags | `iOS`, `Safari`, `GPU process`, `ITW`, `IPC` |
| Link | https://projectzero.google/2023/10/an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.html |

## Resumo

Ian Beer analisa estágio de exploit ITW que, a partir do renderer do Safari, ataca o GPU process e cria IPCs implementadas em JS para alcançar o kernel (AppleM2ScalerCSCDriver).

## Tópicos para estudar

- [ ] Arquitetura de processos do Safari
- [ ] Mach messages e IPC customizados
- [ ] Pivot renderer → GPU process → kernel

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Very useful helper functions](http://www.phrack.org/issues/70/3.html#article)
- [Thomas Dullien's weird machines paper](https://ieeexplore.ieee.org/document/8226852)

**Talk / Slides / Vídeo**

- [Heapple Pie presentation](https://www.synacktiv.com/ressources/Sthack_2018_Heapple_Pie.pdf)

**Blog post / Write-up**

- [Understanding apples binary property list format 281e6da00dbd](https://medium.com/@karaiskc/understanding-apples-binary-property-list-format-281e6da00dbd)
- [See no eval runtime code execution objc](https://codecolor.ist/2021/01/16/see-no-eval-runtime-code-execution-objc/)


## Posts do Project Zero citados neste post

- [133 — Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../2020/133-2020-01-remote-iphone-exploitation-part-3.md)
- [193 — FORCEDENTRY: Sandbox Escape](../2022/193-2022-03-forcedentry-sandbox-escape.md)

---
[⬅ Voltar ao índice](../../README.md)
