# 254 · Testing race conditions with memory access tracing and stack-based delay injection

> **Testando race conditions com tracing e injeção de atraso**

🇺🇸 [Read in English](254-2026-09-maccconc-race-condition.md)

| | |
|---|---|
| **Data** | 2026-09-08 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~16 min (3626 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `delay-injection`, `asan`, `tsan`, `kcov`, `regression-tests` |
| **Post original** | https://projectzero.google/2026/09/maccconc-race-condition.html |

## Resumo

Jann Horn propõe técnica para confirmar/testar races: rastrear acessos a memória (ASAN/TSAN/KCOV) e injetar atrasos baseados em stack para forçar ordens de execução.

## Checklist de estudo

- [ ] Instrumentação de acessos
- [ ] Delay injection
- [ ] Regression tests para races

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [pwnable.kr](http://pwnable.kr/) — Wargame permanente com desafios de pwn do nível iniciante ao muito difícil. <sub>CTF / wargame · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/MAccConc](https://github.com/googleprojectzero/MAccConc) — Rastreamento de acessos à memória e injeção de atrasos para testar race conditions.

## Leia antes

- [🟡 180 Projetando sockfuzzer: fuzzer de syscalls de rede do XNU](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.pt-BR.md "Projetando sockfuzzer: fuzzer de syscalls de rede do XNU")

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

## Referências externas citadas

**Paper / PDF**

- [Snowboard](https://dl.acm.org/doi/10.1145/3477132.3483549)

**Talk / slides / vídeo**

- [Catch me if you can](https://github.com/googleprojectzero/SockFuzzer/blob/main/third_party/concurrence/presentations/catch_me_if_you_can.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=OpQvXGJcH4s)
- [SKI](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/fonseca)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/253-2026-05-pixel-10-exploit.pt-BR.md) · [Próximo post →](../../posts/2026/255-2026-09-windows-dangling-com.pt-BR.md)
