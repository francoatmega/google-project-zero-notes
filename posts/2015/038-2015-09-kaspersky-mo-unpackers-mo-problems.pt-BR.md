# 038 · Kaspersky: Mo Unpackers, Mo Problems.

> **Kaspersky: Mo Unpackers, Mo Problems**

🇺🇸 [Read in English](038-2015-09-kaspersky-mo-unpackers-mo-problems.md)

| | |
|---|---|
| **Data** | 2015-09-22 |
| **Autor** | the notorious Tavis Ormandy |
| **Tempo de leitura** | ~7 min (1508 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Antivírus e produtos de segurança](../../TOPICS.pt-BR.md#components-antivirus), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `kaspersky`, `unpackers`, `ssl-interception` |
| **Post original** | https://projectzero.google/2015/09/kaspersky-mo-unpackers-mo-problems.html |

## Resumo

Tavis aplica fuzzing em escala e auditoria de design ao Kaspersky Antivirus, encontrando falhas sérias em unpackers, IDS de rede, interceptação SSL e escaneamento de arquivos.

## Checklist de estudo

- [ ] Antivírus como superfície de ataque privilegiada
- [ ] Fuzzing em escala
- [ ] Unpackers e parsers de formatos
- [ ] Interceptação SSL insegura

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

## Leia antes

- [🟡 023 Análise e exploração de vulnerabilidade no ESET](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.pt-BR.md "Análise e exploração de vulnerabilidade no ESET")

## Leia depois (posts posteriores que citam este)

- [🟡 044 FireEye: Vulnerability of the Beast](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.pt-BR.md "FireEye: Vulnerability of the Beast")
- [🟡 053 Como comprometer o endpoint corporativo (Symantec)](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.pt-BR.md "Como comprometer o endpoint corporativo (Symantec)")

## Referências externas citadas

**Paper / PDF**

- [Sophos](https://lock.cmpxchg8b.com/sophailv2.pdf)

**Blog post / write-up**

- [Fuzzing at scale](http://googleonlinesecurity.blogspot.com/2011/08/fuzzing-at-scale.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/037-2015-09-stagefrightened.pt-BR.md) · [Próximo post →](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.pt-BR.md)
