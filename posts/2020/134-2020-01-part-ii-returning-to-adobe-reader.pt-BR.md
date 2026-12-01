# 134 · Part II: Returning to Adobe Reader symbols on macOS

> **Parte II: símbolos do Adobe Reader no macOS**

🇺🇸 [Read in English](134-2020-01-part-ii-returning-to-adobe-reader.md)

| | |
|---|---|
| **Data** | 2020-01-30 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~11 min (2533 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin), [Fontes](../../TOPICS.pt-BR.md#components-fonts) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `adobe-reader`, `cooltype`, `mach-o`, `debug-symbols` |
| **CVEs** | [CVE-2019-8042](https://www.cve.org/CVERecord?id=CVE-2019-8042), [CVE-2019-8048](https://www.cve.org/CVERecord?id=CVE-2019-8048) |
| **Série** | [Símbolos do Adobe Reader](../../README.pt-BR.md#series-adobe-reader-symbols) — parte 2 de 2 · ← [parte anterior](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.pt-BR.md) |
| **Post original** | https://projectzero.google/2020/01/part-ii-returning-to-adobe-reader.html |

## Resumo

Analisa símbolos em builds Mach-O do Acrobat e usa-os para entender bugs no CoolType (CVE-2019-8048, 8042).

## Checklist de estudo

- [ ] Mach-O e símbolos
- [ ] Análise de bugs em CoolType

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")
- [🟢 125 A história dos símbolos do Adobe Reader](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.pt-BR.md "A história dos símbolos do Adobe Reader")

<details><summary>Seções do post original</summary>

- Review of core Acrobat Mach-O images
- Digging into the CoolType symbols
- Analyzing issue #1888 (CVE-2019-8048)
- Analyzing issue #1891 (CVE-2019-8042)
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md) · [Próximo post →](../../posts/2020/135-2020-02-several-months-in-life-of-part1.pt-BR.md)
