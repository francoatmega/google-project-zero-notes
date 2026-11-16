# A year of Windows kernel font fuzzing #2: the techniques

> **Um ano de fuzzing de fontes #2 - técnicas**

| Campo | Valor |
|---|---|
| Nº | 054 |
| Data | 2016-07-01 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~6561 palavras (~29 min de leitura) |
| Tags | `fuzzing`, `Windows kernel`, `Bochs`, `fonts` |
| Link | https://projectzero.google/2016/07/a-year-of-windows-kernel-font-fuzzing-2.html |

## Resumo

Detalha as técnicas: preparação de corpus, mutação de TTF/OTF, geração de programas TrueType, fuzzing do kernel dentro do Bochs, harness cliente, detecção de bugcheck, reprodução e minimização.

## Tópicos para estudar

- [ ] Construção e minimização de corpus
- [ ] Mutação de formatos binários estruturados
- [ ] Gerar programas de hinting TrueType
- [ ] Fuzzing de kernel em emulador (Bochs)
- [ ] Minimização de crashes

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

## Posts do Project Zero citados neste post

- [052 — A year of Windows kernel font fuzzing #1: the results](052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md)

---
[⬅ Voltar ao índice](../../README.md)
