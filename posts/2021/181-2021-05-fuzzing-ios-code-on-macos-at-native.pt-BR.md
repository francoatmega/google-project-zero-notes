# 181 · Fuzzing iOS code on macOS at native speed

> **Fuzzing de código iOS no macOS em velocidade nativa**

🇺🇸 [Read in English](181-2021-05-fuzzing-ios-code-on-macos-at-native.md)

| | |
|---|---|
| **Data** | 2021-05-20 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~12 min (2693 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios), [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `m1`, `apple-silicon`, `interposition`, `no-jailbreak` |
| **Post original** | https://projectzero.google/2021/05/fuzzing-ios-code-on-macos-at-native.html |

## Resumo

Em Macs M1, binários iOS podem rodar nativamente; o post mostra como carregar e fuzzar bibliotecas iOS no macOS (runner/interpose).

## Checklist de estudo

- [ ] Rodar código iOS no macOS ARM
- [ ] Interposição de funções
- [ ] Fuzzing sem jailbreak

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

<details><summary>Seções do post original</summary>

- The Goal
- The Kernel
- Userspace
- Fuzzing
- Conclusion
- Attachment 1: runner.c
- Attachment 2: interpose.c

</details>

## Referências externas citadas

**Blog post / write-up**

- [Mac app store sandbox escape](https://saagarjha.com/blog/2020/05/20/mac-app-store-sandbox-escape/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.pt-BR.md) · [Próximo post →](../../posts/2021/182-2021-06-an-epyc-escape-case-study-of-kvm.pt-BR.md)
