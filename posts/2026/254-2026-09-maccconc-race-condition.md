# Testing race conditions with memory access tracing and stack-based delay injection

> **Testando race conditions com tracing e injeção de atraso**

| Campo | Valor |
|---|---|
| Nº | 254 |
| Data | 2026-09-08 |
| Autor | Jann Horn |
| Tamanho | ~3626 palavras (~16 min de leitura) |
| Tags | `race conditions`, `kernel`, `testing`, `TSAN` |
| Link | https://projectzero.google/2026/09/maccconc-race-condition.html |

## Resumo

Jann Horn propõe técnica para confirmar/testar races: rastrear acessos a memória (ASAN/TSAN/KCOV) e injetar atrasos baseados em stack para forçar ordens de execução.

## Tópicos para estudar

- [ ] Instrumentação de acessos
- [ ] Delay injection
- [ ] Regression tests para races

<details><summary>Seções do post original</summary>

- Summary
- Prior work
- Discovering memory accesses that could contribute to race conditions (communication points)
- Implementation detail: ASAN and TSAN
- Implementation detail: KCOV and background work
- Stable identifiers for memory accesses across runs: count-augmented stack traces
- Forcing execution orderings with delay injection
- Constraint-style delay injection (A-happens-before-B)
- Fully specified ordering (context-switch-style)
- Demo: automatic testing
- Demo: GUI
- Implementation status
- Future work
- Use fully specified orderings instead of constraint-style for manual tooling
- Type information for human-readable memory access traces
- Higher-level memory access feedback
- Detecting impossible orderings faster: Deadlock detection
- Fuzzing: Building up test cases with potential communication points like Snowboard
- KCOV output to host-shared memory

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Snowboard](https://dl.acm.org/doi/10.1145/3477132.3483549)

**Talk / Slides / Vídeo**

- [Catch me if you can](https://github.com/googleprojectzero/SockFuzzer/blob/main/third_party/concurrence/presentations/catch_me_if_you_can.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=OpQvXGJcH4s)
- [SKI](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/fonseca)


## Posts do Project Zero citados neste post

- [180 — Designing sockfuzzer, a network syscall fuzzer for XNU](../2021/180-2021-04-designing-sockfuzzer-network-syscall.md)

---
[⬅ Voltar ao índice](../../README.md)
