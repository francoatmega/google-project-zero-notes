# Escaping the Chrome Sandbox with RIDL

> **Escapando do sandbox do Chrome com RIDL**

| Campo | Valor |
|---|---|
| Nº | 138 |
| Data | 2020-02-15 |
| Autor | Stephen Röttger |
| Tamanho | ~2657 palavras (~12 min de leitura) |
| Tags | `Chrome`, `MDS`, `side-channel`, `sandbox` |
| Link | https://projectzero.google/2020/02/escaping-chrome-sandbox-with-ridl.html |

## Resumo

Vazamentos microarquiteturais (RIDL/MFBDS, TAA) podem ler memória de outros processos e serem usados para escapar do sandbox do Chrome.

## Tópicos para estudar

- [ ] MDS / RIDL / TAA
- [ ] Leak cross-process
- [ ] Hyper-threading e microcode

<details><summary>Seções do post original</summary>

- Background
- RIDL
- Microarchitectural Fill Buffer Data Sampling (MFBDS)
- TSX Asynchronous Abort (TAA)
- Summary

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Paper](https://mdsattacks.com/files/ridl.pdf)

**Talk / Slides / Vídeo**

- [Slides](https://mdsattacks.com/slides/slides.html)

**Blog post / Write-up**

- [Intel’s deep dive](https://software.intel.com/security-software-guidance/insights/deep-dive-intel-analysis-microarchitectural-data-sampling)
- [RIDL and ZombieLoad](https://github.com/pietroborrello/RIDL-and-ZombieLoad)
- [MLPDS exploit](https://gamozolabs.github.io/metrology/2019/12/30/load-port-monitor.html#multi-architectural-load-port-data-sampling-mlpds)
- [Navigation preload](https://developers.google.com/web/updates/2017/02/navigation-preload)


## Posts do Project Zero citados neste post

- [059 — Breaking the Chain](../2016/059-2016-11-breaking-chain.md)
- [112 — Trashing the Flow of Data](../2019/112-2019-05-trashing-flow-of-data.md)

---
[⬅ Voltar ao índice](../../README.md)
