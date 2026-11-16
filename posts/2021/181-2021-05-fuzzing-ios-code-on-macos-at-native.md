# Fuzzing iOS code on macOS at native speed

> **Fuzzing de código iOS no macOS em velocidade nativa**

| Campo | Valor |
|---|---|
| Nº | 181 |
| Data | 2021-05-20 |
| Autor | Samuel Groß |
| Tamanho | ~2870 palavras (~12 min de leitura) |
| Tags | `iOS`, `macOS`, `M1`, `fuzzing` |
| Link | https://projectzero.google/2021/05/fuzzing-ios-code-on-macos-at-native.html |

## Resumo

Em Macs M1, binários iOS podem rodar nativamente; o post mostra como carregar e fuzzar bibliotecas iOS no macOS (runner/interpose).

## Tópicos para estudar

- [ ] Rodar código iOS no macOS ARM
- [ ] Interposição de funções
- [ ] Fuzzing sem jailbreak

<details><summary>Seções do post original</summary>

- The Goal
- The Kernel
- Userspace
- Fuzzing
- Conclusion
- Attachment 1: runner.c
- Attachment 2: interpose.c

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Mac app store sandbox escape](https://saagarjha.com/blog/2020/05/20/mac-app-store-sandbox-escape/)


---
[⬅ Voltar ao índice](../../README.md)
