# JITSploitation I: A JIT Bug

> **JITSploitation I: um bug de JIT**

| Campo | Valor |
|---|---|
| Nº | 157 |
| Data | 2020-09-01 |
| Autor | Samuel Groß |
| Tamanho | ~3307 palavras (~14 min de leitura) |
| Tags | `Safari`, `JSC`, `JIT`, `CSE` |
| Link | https://projectzero.google/2020/09/jitsploitation-one.html |

## Resumo

Série de Samuel Groß: bug CVE-2020-9802 em CSE no JIT do JavaScriptCore levando a out-of-bounds, addrof e fakeobj.

## Tópicos para estudar

- [ ] Common-Subexpression Elimination
- [ ] Bugs de JIT
- [ ] addrof/fakeobj

<details><summary>Seções do post original</summary>

- Introduction
- Common-Subexpression Elimination (CSE)
- The Bug
- Achieving Out-Of-Bounds
- Addrof/Fakeobj
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)

**Blog post / Write-up**

- [An introduction to speculative optimization in v8](https://ponyfoo.com/articles/an-introduction-to-speculative-optimization-in-v8)
- [Speculation in javascriptcore](https://webkit.org/blog/10308/speculation-in-javascriptcore/)
- [Revisiting javascriptcore internals boxed vs unboxed browser 0x06](https://liveoverflow.com/revisiting-javascriptcore-internals-boxed-vs-unboxed-browser-0x06/)


## Posts do Project Zero citados neste post

- [159 — JITSploitation II: Getting Read/Write](159-2020-09-jitsploitation-two.md)

---
[⬅ Voltar ao índice](../../README.md)
