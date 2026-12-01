# 136 · A day^W^W Several months in the life of Project Zero - Part 2: The Chrome exploit of suffering

> **Vários meses na vida do PZ - parte 2: o exploit**

🇺🇸 [Read in English](136-2020-02-several-months-in-life-of-part2.md)

| | |
|---|---|
| **Data** | 2020-02-11 |
| **Autor** | Sergei Glazunov and Mark Brand |
| **Tempo de leitura** | ~18 min (4241 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw) |
| **Palavras-chave** | `chrome`, `partitionalloc`, `websocketframe`, `stl-containers` |
| **Série** | [Vários meses na vida do Project Zero](../../README.pt-BR.md#series-chrome-suffering) — parte 2 de 2 · ← [parte anterior](../../posts/2020/135-2020-02-several-months-in-life-of-part1.pt-BR.md) |
| **Post original** | https://projectzero.google/2020/02/several-months-in-life-of-part2.html |

## Resumo

Exploração do bug do HttpCache: objetos alvo (STL containers, WebSocketFrame), padrões de alocação, infoleak e execução de código no network stack.

## Checklist de estudo

- [ ] Exploração de bugs no network stack
- [ ] Heap shaping com PartitionAlloc
- [ ] Infoleak e code execution

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 135 Vários meses na vida do PZ - parte 1: o bug do Chrome](../../posts/2020/135-2020-02-several-months-in-life-of-part1.pt-BR.md "Vários meses na vida do PZ - parte 1: o bug do Chrome")

<details><summary>Seções do post original</summary>

- Introduction
- Chapter 4. The Exploit.
- NetToMojoPendingBuffer
- Going after STL containers.
- WatcherDispatcher.
- WebSocketFrame
- Allocation Patterns
- Infoleak
- Code Execution
- Recap: Component breakdown
- Chapter 5. More reliable exploit
- Cookie-based heap grooming
- Chapter 6. Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/135-2020-02-several-months-in-life-of-part1.pt-BR.md) · [Próximo post →](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.pt-BR.md)
