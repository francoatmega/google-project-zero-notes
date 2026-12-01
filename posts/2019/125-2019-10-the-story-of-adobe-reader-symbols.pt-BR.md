# 125 · The story of Adobe Reader symbols

> **A história dos símbolos do Adobe Reader**

🇺🇸 [Read in English](125-2019-10-the-story-of-adobe-reader-symbols.md)

| | |
|---|---|
| **Data** | 2019-10-08 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~9 min (2142 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin), [Fontes](../../TOPICS.pt-BR.md#components-fonts) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `adobe-reader`, `debug-symbols`, `crash-triage` |
| **Série** | [Símbolos do Adobe Reader](../../README.pt-BR.md#series-adobe-reader-symbols) — parte 1 de 2 · [próxima parte](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.pt-BR.md) → |
| **Post original** | https://projectzero.google/2019/10/the-story-of-adobe-reader-symbols.html |

## Resumo

Jurczyk descobre versões antigas do Reader para Unix com símbolos de debug e mostra como usá-los para entender componentes e classificar crashes.

## Checklist de estudo

- [ ] Engenharia reversa com símbolos
- [ ] Fontes alternativas de símbolos
- [ ] Triagem de crashes

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")

## Leia depois (posts posteriores que citam este)

- [🟡 134 Parte II: símbolos do Adobe Reader no macOS](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.pt-BR.md "Parte II: símbolos do Adobe Reader no macOS")
- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")

<details><summary>Seções do post original</summary>

- Adobe Reader debug symbols
- Putting the symbols to use

</details>

## Referências externas citadas

**Paper / PDF**

- [Infiltrate 2016 Pwning Adobe Reader with XFA](https://github.com/bitshifter123/arpwn/blob/master/slidedecks/Infiltrate_2016_-_Pwning_Adobe_Reader_with_XFA.pdf)

**Talk / slides / vídeo**

- [One font vulnerability to rule them all](https://j00ru.vexillium.org/slides/2015/recon.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/124-2019-09-windows-exploitation-tricks-spoofing.pt-BR.md) · [Próximo post →](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.pt-BR.md)
