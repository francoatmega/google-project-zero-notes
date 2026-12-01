# 002 · pwn4fun Spring 2014 - Safari - Part I

> **pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)**

🇺🇸 [Read in English](002-2014-07-pwn4fun-spring-2014-safari-part-i.md)

| | |
|---|---|
| **Data** | 2014-07-24 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~18 min (4148 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine) |
| **Classes de bug** | [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `safari`, `javascriptcore`, `webkit`, `pwn4fun`, `lp64` |
| **Série** | [pwn4fun Safari](../../README.pt-BR.md#series-pwn4fun-safari) — parte 1 de 2 · [próxima parte](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md) → |
| **Post original** | https://projectzero.google/2014/07/pwn4fun-spring-2014-safari-part-i_24.html |

## Resumo

Ian Beer descreve o exploit usado no pwn4fun (CanSecWest 2014) contra o Safari: um bug de truncamento de inteiro no JavaScriptCore transformado em cópias sem limite, leak de endereços, primitivas de alocação/liberação e execução de código via ROP dentro do renderer sandboxed.

## Checklist de estudo

- [ ] Variant analysis: achar bugs novos a partir de patches antigos
- [ ] Integer truncation em LP64 e cópias unbounded
- [ ] Heap feng shui no WebKit/JSC
- [ ] Info leaks: base do WebCore e endereço de strings JS
- [ ] Construção de ROP payload no renderer

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 010 pwn4fun 2014 Safari - Parte II (kernel/sandbox)](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md "pwn4fun 2014 Safari - Parte II (kernel/sandbox)")
- [🟡 018 Domando a wild copy: Parallel Thread Corruption](../../posts/2015/018-2015-03-taming-wild-copy-parallel-thread.pt-BR.md "Domando a wild copy: Parallel Thread Corruption")
- [🟡 024 O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md "O que é uma 'boa' vulnerabilidade de memory corruption? (parte 1/4)")
- [🟢 025 Quando 'int' é o novo 'short'](../../posts/2015/025-2015-07-when-int-is-new-short.pt-BR.md "Quando 'int' é o novo 'short'")

<details><summary>Seções do post original</summary>

- LP64
- Exploiting unbounded copies
- The heap
- Leaking useful addresses
- Allocation and free primitives
- Leaking useful things
- WebCore base address leak
- Arbitrary javascript string address leak
- Code execution
- ROP payload

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [immunityinc.com/infiltrate/archives/webkit_heap.pdf](https://immunityinc.com/infiltrate/archives/webkit_heap.pdf)
- [BH US 12 Serna Leak Era Slides](https://media.blackhat.com/bh-us-12/Briefings/Serna/BH_US_12_Serna_Leak_Era_Slides.pdf)

**Blog post / write-up**

- [Pwning lulzand charity](http://www.pwn2own.com/2014/03/pwning-lulzand-charity/)
- [Heap feng shui](http://www.phreedom.org/research/heap-feng-shui/heap-feng-shui.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/001-2014-07-announcing-project-zero.pt-BR.md) · [Próximo post →](../../posts/2014/003-2014-07-mac-os-x-and-iphone-sandbox-escapes.pt-BR.md)
