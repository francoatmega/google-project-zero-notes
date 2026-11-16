# MTE As Implemented, Part 3: The Kernel

> **MTE na prática, parte 3: o kernel**

| Campo | Valor |
|---|---|
| Nº | 213 |
| Data | 2023-08-02 |
| Autor | Mark Brand |
| Tamanho | ~1127 palavras (~5 min de leitura) |
| Tags | `ARM`, `MTE`, `kernel` |
| Link | https://projectzero.google/2023/08/mte-as-implemented-part-3-kernel.html |

## Resumo

Implicações e problemas específicos de usar MTE no kernel (acessos sem tag, alocadores, contextos especiais).

## Tópicos para estudar

- [ ] MTE no kernel Linux
- [ ] Limitações específicas do kernel

<details><summary>Seções do post original</summary>

- Background
- Kernel-specific problems
- [1] A hard mitigation that does not provide deterministic protection, but which can be universally bypassed by the attacker "winning" a probabilistic condition, in the case of MTE (with 4 tag bits available, likely with one value reserved) this would probably imply a 1/15 chance of success.

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)


## Posts do Project Zero citados neste post

- [185 — How a simple Linux kernel memory corruption bug can lead to complete system compromise](../2021/185-2021-10-how-simple-linux-kernel-memory.md)
- [199 — The curious tale of a fake Carrier.app](../2022/199-2022-06-curious-case-carrier-app.md)
- [211 — MTE As Implemented, Part 1: Implementation Testing](211-2023-08-mte-as-implemented-part-1.md)
- [212 — MTE As Implemented, Part 2: Mitigation Case Studies](212-2023-08-mte-as-implemented-part-2-mitigation.md)

---
[⬅ Voltar ao índice](../../README.md)
