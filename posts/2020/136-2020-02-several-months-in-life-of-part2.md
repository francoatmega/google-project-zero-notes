# A day^W^W Several months in the life of Project Zero - Part 2: The Chrome exploit of suffering

> **Vários meses na vida do PZ - parte 2: o exploit**

| Campo | Valor |
|---|---|
| Nº | 136 |
| Data | 2020-02-11 |
| Autor | Sergei Glazunov and Mark Brand |
| Tamanho | ~4241 palavras (~18 min de leitura) |
| Tags | `Chrome`, `network`, `exploit` |
| Link | https://projectzero.google/2020/02/several-months-in-life-of-part2.html |

## Resumo

Exploração do bug do HttpCache: objetos alvo (STL containers, WebSocketFrame), padrões de alocação, infoleak e execução de código no network stack.

## Tópicos para estudar

- [ ] Exploração de bugs no network stack
- [ ] Heap shaping com PartitionAlloc
- [ ] Infoleak e code execution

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

## Posts do Project Zero citados neste post

- [135 — A day^W^W Several months in the life of Project Zero - Part 1: The Chrome bug of suffering](135-2020-02-several-months-in-life-of-part1.md)

---
[⬅ Voltar ao índice](../../README.md)
