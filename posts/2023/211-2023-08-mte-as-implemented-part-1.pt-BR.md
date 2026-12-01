# 211 · MTE As Implemented, Part 1: Implementation Testing

> **MTE na prática, parte 1: testes de implementação**

🇺🇸 [Read in English](211-2023-08-mte-as-implemented-part-1.md)

| | |
|---|---|
| **Data** | 2023-08-02 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~15 min (3396 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android), [Hardware / CPU](../../TOPICS.pt-BR.md#platforms-hardware) |
| **Componentes** | [Microarquitetura de CPU](../../TOPICS.pt-BR.md#components-cpu), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Side channel / bug de hardware](../../TOPICS.pt-BR.md#bug_classes-side-channel), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Memory tagging (MTE)](../../TOPICS.pt-BR.md#techniques-mte), [Execução especulativa](../../TOPICS.pt-BR.md#techniques-speculative-execution), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `arm`, `memory-tagging`, `sync-async`, `mte-as-implemented` |
| **Série** | [MTE As Implemented](../../README.pt-BR.md#series-mte-as-implemented) — parte 1 de 5 · [próxima parte](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md) → |
| **Post original** | https://projectzero.google/2023/08/mte-as-implemented-part-1.html |

## Resumo

Mark Brand testa em hardware pré-produção a Memory Tagging Extension do ARM: MTE não bloqueia Spectre, tag checks podem vazar por side-channel, e há problemas de software (syscalls, signal handlers, bypass genérico em multi-thread no modo ASYNC).

## Checklist de estudo

- [ ] Funcionamento do MTE (tags de 4 bits, SYNC vs ASYNC)
- [ ] MTE e execução especulativa
- [ ] Argumentos de syscall não checados
- [ ] Signal handlers e bypass em ambientes multi-thread

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [SafeSide (Google)](https://github.com/google/safeside) — Demonstrações pequenas e executáveis de vazamentos por execução especulativa no estilo Spectre. <sub>lab · intermediário</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — Os papers originais de Meltdown e Spectre, FAQ e links para PoCs. <sub>leitura · avançado</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 212 MTE na prática, parte 2: estudos de caso de mitigação](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md "MTE na prática, parte 2: estudos de caso de mitigação")
- [🔴 213 MTE na prática, parte 3: o kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md "MTE na prática, parte 3: o kernel")
- [🟢 214 Resumo: MTE na prática](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md "Resumo: MTE na prática")

<details><summary>Seções do post original</summary>

- Background
- Terminology
- Hardware Implementation
- 1. Does MTE block Spectre? (NO)
- 2. Does tag-check success/failure have a measurable impact on the speculation window length? (Probably NOT)
- Software Implementation
- 1. Handling of system call arguments [ASYNC]
- 2. Handling of system call arguments [SYNC]
- 3. New dangers in signal handlers [ASYNC].
- 4. Generic bypass in multi-threaded environments [ASYNC].
- How wide are these windows?
- [1] It is known/expected that Spectre-type attacks are possible to leak pointer values from memory.
- [2] ARM indicated that this should not be the case (this potential weakness was raised with them early in the MTE design process).
- [3] This assumes that the attacker can't construct a side-channel allowing them to determine when a timer interrupt has happened in the target process, which seems like a reasonable assumption in a remote media-parsing scenario, but less so in the context of a local privilege elevation.
- [4] 95% is a rough estimate - part 2 discusses the reasoning here in more detail; but note that we would consider this a rough reference point for what attackers will likely work towards, and not a hard limit.

</details>

## Referências externas citadas

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/210-2023-04-technical-report-into-intel-tdx.pt-BR.md) · [Próximo post →](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md)
