# 138 · Escaping the Chrome Sandbox with RIDL

> **Escapando do sandbox do Chrome com RIDL**

🇺🇸 [Read in English](138-2020-02-escaping-chrome-sandbox-with-ridl.md)

| | |
|---|---|
| **Data** | 2020-02-15 |
| **Autor** | Stephen Röttger |
| **Tempo de leitura** | ~12 min (2657 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Microarquitetura de CPU](../../TOPICS.pt-BR.md#components-cpu), [Navegador](../../TOPICS.pt-BR.md#components-browser), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Side channel / bug de hardware](../../TOPICS.pt-BR.md#bug_classes-side-channel) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Execução especulativa](../../TOPICS.pt-BR.md#techniques-speculative-execution) |
| **Palavras-chave** | `ridl`, `mds`, `mfbds`, `taa`, `chrome` |
| **Post original** | https://projectzero.google/2020/02/escaping-chrome-sandbox-with-ridl.html |

## Resumo

Vazamentos microarquiteturais (RIDL/MFBDS, TAA) podem ler memória de outros processos e serem usados para escapar do sandbox do Chrome.

## Checklist de estudo

- [ ] MDS / RIDL / TAA
- [ ] Leak cross-process
- [ ] Hyper-threading e microcode

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [SafeSide (Google)](https://github.com/google/safeside) — Demonstrações pequenas e executáveis de vazamentos por execução especulativa no estilo Spectre. <sub>lab · intermediário</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — Os papers originais de Meltdown e Spectre, FAQ e links para PoCs. <sub>leitura · avançado</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟢 059 Breaking the Chain - mitigando Win32k no Chrome](../../posts/2016/059-2016-11-breaking-chain.pt-BR.md "Breaking the Chain - mitigando Win32k no Chrome")
- [🔴 112 Trashing the Flow of Data (TurboFan)](../../posts/2019/112-2019-05-trashing-flow-of-data.pt-BR.md "Trashing the Flow of Data (TurboFan)")

<details><summary>Seções do post original</summary>

- Background
- RIDL
- Microarchitectural Fill Buffer Data Sampling (MFBDS)
- TSX Asynchronous Abort (TAA)
- Summary

</details>

## Referências externas citadas

**Paper / PDF**

- [Paper](https://mdsattacks.com/files/ridl.pdf)

**Talk / slides / vídeo**

- [Slides](https://mdsattacks.com/slides/slides.html)

**Blog post / write-up**

- [Intel’s deep dive](https://software.intel.com/security-software-guidance/insights/deep-dive-intel-analysis-microarchitectural-data-sampling)
- [RIDL and ZombieLoad](https://github.com/pietroborrello/RIDL-and-ZombieLoad)
- [MLPDS exploit](https://gamozolabs.github.io/metrology/2019/12/30/load-port-monitor.html#multi-architectural-load-port-data-sampling-mlpds)
- [Navigation preload](https://developers.google.com/web/updates/2017/02/navigation-preload)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.pt-BR.md) · [Próximo post →](../../posts/2020/139-2020-04-tfw-you-get-really-excited-you-patch.pt-BR.md)
