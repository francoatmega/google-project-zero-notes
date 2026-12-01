# 085 · Drawing Outside the Box: Precision Issues in Graphic Libraries

> **Drawing Outside the Box: precisão em bibliotecas gráficas**

🇺🇸 [Read in English](085-2018-07-drawing-outside-box-precision-issues-in.md)

| | |
|---|---|
| **Data** | 2018-07-26 |
| **Autor** | Mark Brand and Ivan Fratric |
| **Tempo de leitura** | ~22 min (5160 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `skia`, `swiftshader`, `floating-point`, `rasterisation`, `bug-class` |
| **Post original** | https://projectzero.google/2018/07/drawing-outside-box-precision-issues-in.html |

## Resumo

Classe rara de bugs: aritmética de precisão limitada (float) invalidando suposições de segurança em SwiftShader e Skia, levando a escrita fora dos limites.

## Checklist de estudo

- [ ] Erros de precisão de ponto flutuante
- [ ] Rasterização e clipping
- [ ] SwiftShader e Skia no Chrome

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟡 075 The Great DOM Fuzz-off of 2017](../../posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.pt-BR.md "The Great DOM Fuzz-off of 2017")

## Leia depois (posts posteriores que citam este)

- [🔴 094 Heap Feng Shader: explorando SwiftShader no Chrome](../../posts/2018/094-2018-10-heap-feng-shader-exploiting-swiftshader.pt-BR.md "Heap Feng Shader: explorando SwiftShader no Chrome")
- [🟡 106 O curioso caso da Convexity Confusion (Skia)](../../posts/2019/106-2019-02-the-curious-case-of-convexity-confusion.pt-BR.md "O curioso caso da Convexity Confusion (Skia)")

<details><summary>Seções do post original</summary>

- SwiftShader
- Skia
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Universal rendering with swiftshader](https://blog.chromium.org/2016/06/universal-rendering-with-swiftshader.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.pt-BR.md) · [Próximo post →](../../posts/2018/086-2018-08-adventures-in-vulnerability-reporting.pt-BR.md)
