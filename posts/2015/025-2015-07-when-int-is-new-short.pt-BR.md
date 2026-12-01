# 025 · When ‘int’ is the new ‘short’

> **Quando 'int' é o novo 'short'**

🇺🇸 [Read in English](025-2015-07-when-int-is-new-short.md)

| | |
|---|---|
| **Data** | 2015-07-07 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~4 min (1022 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `chrome`, `iobuffer`, `integer-truncation`, `api-design` |
| **Post original** | https://projectzero.google/2015/07/when-int-is-new-short.html |

## Resumo

Bug no Chrome causado pelo design da API IOBuffer, que usa int para tamanhos: truncamento de inteiros em buffers grandes leva a overflow.

## Checklist de estudo

- [ ] Integer truncation (size_t → int)
- [ ] Design de APIs como fonte de bugs
- [ ] Network stack do Chrome

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 002 pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md "pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)")

## Leia depois (posts posteriores que citam este)

- [🔴 056 Return to libstagefright: explorando libutils no Android](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.pt-BR.md "Return to libstagefright: explorando libutils no Android")

## Referências externas citadas

**Blog post / write-up**

- [Chrome sandbox part 1 of 3 overview](http://blog.azimuthsecurity.com/2010/05/chrome-sandbox-part-1-of-3-overview.html)
- [Tale of two pwnies part 1](http://blog.chromium.org/2012/05/tale-of-two-pwnies-part-1.html)
- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md) · [Próximo post →](../../posts/2015/026-2015-07-from-inter-to-intra-gaining-reliability.pt-BR.md)
