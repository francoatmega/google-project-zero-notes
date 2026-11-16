# MTE As Implemented, Part 1: Implementation Testing

> **MTE na prática, parte 1: testes de implementação**

| Campo | Valor |
|---|---|
| Nº | 211 |
| Data | 2023-08-02 |
| Autor | Mark Brand |
| Tamanho | ~3628 palavras (~16 min de leitura) |
| Tags | `ARM`, `MTE`, `mitigações`, `Spectre` |
| Link | https://projectzero.google/2023/08/mte-as-implemented-part-1.html |

## Resumo

Mark Brand testa em hardware pré-produção a Memory Tagging Extension do ARM: MTE não bloqueia Spectre, tag checks podem vazar por side-channel, e há problemas de software (syscalls, signal handlers, bypass genérico em multi-thread no modo ASYNC).

## Tópicos para estudar

- [ ] Funcionamento do MTE (tags de 4 bits, SYNC vs ASYNC)
- [ ] MTE e execução especulativa
- [ ] Argumentos de syscall não checados
- [ ] Signal handlers e bypass em ambientes multi-thread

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)


## Posts do Project Zero citados neste post

- [212 — MTE As Implemented, Part 2: Mitigation Case Studies](212-2023-08-mte-as-implemented-part-2-mitigation.md)

---
[⬅ Voltar ao índice](../../README.md)
