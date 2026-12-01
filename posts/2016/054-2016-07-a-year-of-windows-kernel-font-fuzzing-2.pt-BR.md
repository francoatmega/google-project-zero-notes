# 054 · A year of Windows kernel font fuzzing #2: the techniques

> **Um ano de fuzzing de fontes #2 - técnicas**

🇺🇸 [Read in English](054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md)

| | |
|---|---|
| **Data** | 2016-07-01 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~29 min (6561 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Fontes](../../TOPICS.pt-BR.md#components-fonts) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `bochs`, `truetype`, `opentype`, `corpus-minimisation`, `bugcheck` |
| **Série** | [Um ano de fuzzing de fontes no kernel Windows](../../README.pt-BR.md#series-windows-font-fuzzing) — parte 2 de 2 · ← [parte anterior](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md) |
| **Post original** | https://projectzero.google/2016/07/a-year-of-windows-kernel-font-fuzzing-2.html |

## Resumo

Detalha as técnicas: preparação de corpus, mutação de TTF/OTF, geração de programas TrueType, fuzzing do kernel dentro do Bochs, harness cliente, detecção de bugcheck, reprodução e minimização.

## Checklist de estudo

- [ ] Construção e minimização de corpus
- [ ] Mutação de formatos binários estruturados
- [ ] Gerar programas de hinting TrueType
- [ ] Fuzzing de kernel em emulador (Bochs)
- [ ] Minimização de crashes

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/BrokenType](https://github.com/googleprojectzero/BrokenType) — Conjunto de ferramentas de fuzzing de fontes TrueType/OpenType (arquivado).

## Leia antes

- [🟢 052 Um ano de fuzzing de fontes no kernel Windows #1 - resultados](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md "Um ano de fuzzing de fontes no kernel Windows #1 - resultados")

## Leia depois (posts posteriores que citam este)

- [🟡 067 Notas sobre fuzzing do Uniscribe](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.pt-BR.md "Notas sobre fuzzing do Uniscribe")
- [🟡 218 Windows Registry Adventure #1: introdução e resultados](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.pt-BR.md "Windows Registry Adventure #1: introdução e resultados")

<details><summary>Seções do post original</summary>

- Technical details
- Preparing the input corpus
- Mutating TTF & OTF
- Generating TTF programs
- Kernel fuzzing in Bochs
- The client harness
- Optimizing the system and detecting bugchecks
- Reproducing crashes
- Minimizing samples
- Future work
- Summary

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.pt-BR.md) · [Próximo post →](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.pt-BR.md)
