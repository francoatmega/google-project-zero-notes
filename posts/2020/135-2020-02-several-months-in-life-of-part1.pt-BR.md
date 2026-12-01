# 135 · A day^W^W Several months in the life of Project Zero - Part 1: The Chrome bug of suffering

> **Vários meses na vida do PZ - parte 1: o bug do Chrome**

🇺🇸 [Read in English](135-2020-02-several-months-in-life-of-part1.md)

| | |
|---|---|
| **Data** | 2020-02-11 |
| **Autor** | Sergei Glazunov and Mark Brand |
| **Tempo de leitura** | ~14 min (3199 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `chrome`, `httpcache`, `root-cause-analysis`, `flaky-crash` |
| **Série** | [Vários meses na vida do Project Zero](../../README.pt-BR.md#series-chrome-suffering) — parte 1 de 2 · [próxima parte](../../posts/2020/136-2020-02-several-months-in-life-of-part2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2020/02/several-months-in-life-of-part1.html |

## Resumo

A investigação de um crash raro do Chrome Android no HttpCache::Transaction até achar a causa raiz.

## Checklist de estudo

- [ ] Reproduzir crashes intermitentes
- [ ] HttpCache do Chrome
- [ ] Análise de causa raiz

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 136 Vários meses na vida do PZ - parte 2: o exploit](../../posts/2020/136-2020-02-several-months-in-life-of-part2.pt-BR.md "Vários meses na vida do PZ - parte 2: o exploit")

<details><summary>Seções do post original</summary>

- Introduction
- Chapter 1: The Test-case
- Chapter 2: HttpCache::Transaction
- Chapter 3: It lives!
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Chrome’s tracing](https://www.chromium.org/developers/how-tos/trace-event-profiling-tool)
- [Part1 anim1.png](https://1.bp.blogspot.com/-RoSYTFnTrrI/XkMWbFWrmCI/AAAAAAAAC_A/a_vGTwjB3iYiJjSGpb_cBE29zDVf_jUWgCEwYBhgL/s1600/part1_anim1.png)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/134-2020-01-part-ii-returning-to-adobe-reader.pt-BR.md) · [Próximo post →](../../posts/2020/136-2020-02-several-months-in-life-of-part2.pt-BR.md)
