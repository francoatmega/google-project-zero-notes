# 213 · MTE As Implemented, Part 3: The Kernel

> **MTE na prática, parte 3: o kernel**

🇺🇸 [Read in English](213-2023-08-mte-as-implemented-part-3-kernel.md)

| | |
|---|---|
| **Data** | 2023-08-02 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~4 min (991 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android), [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Memory tagging (MTE)](../../TOPICS.pt-BR.md#techniques-mte) |
| **Palavras-chave** | `arm`, `kernel-mte`, `mte-as-implemented` |
| **Série** | [MTE As Implemented](../../README.pt-BR.md#series-mte-as-implemented) — parte 3 de 5 · ← [parte anterior](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md) · [próxima parte](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md) → |
| **Post original** | https://projectzero.google/2023/08/mte-as-implemented-part-3-kernel.html |

## Resumo

Implicações e problemas específicos de usar MTE no kernel (acessos sem tag, alocadores, contextos especiais).

## Checklist de estudo

- [ ] MTE no kernel Linux
- [ ] Limitações específicas do kernel

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")
- [🔴 199 A curiosa história de um Carrier.app falso](../../posts/2022/199-2022-06-curious-case-carrier-app.pt-BR.md "A curiosa história de um Carrier.app falso")
- [🔴 211 MTE na prática, parte 1: testes de implementação](../../posts/2023/211-2023-08-mte-as-implemented-part-1.pt-BR.md "MTE na prática, parte 1: testes de implementação")
- [🔴 212 MTE na prática, parte 2: estudos de caso de mitigação](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md "MTE na prática, parte 2: estudos de caso de mitigação")

## Leia depois (posts posteriores que citam este)

- [🟢 214 Resumo: MTE na prática](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md "Resumo: MTE na prática")

<details><summary>Seções do post original</summary>

- Background
- Kernel-specific problems
- [1] A hard mitigation that does not provide deterministic protection, but which can be universally bypassed by the attacker "winning" a probabilistic condition, in the case of MTE (with 4 tag bits available, likely with one value reserved) this would probably imply a 1/15 chance of success.

</details>

## Referências externas citadas

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md) · [Próximo post →](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md)
