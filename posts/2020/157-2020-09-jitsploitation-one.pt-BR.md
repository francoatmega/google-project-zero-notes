# 157 · JITSploitation I: A JIT Bug

> **JITSploitation I: um bug de JIT**

🇺🇸 [Read in English](157-2020-09-jitsploitation-one.md)

| | |
|---|---|
| **Data** | 2020-09-01 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~14 min (3307 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug de compilador JIT](../../TOPICS.pt-BR.md#bug_classes-jit-bug), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw) |
| **Palavras-chave** | `javascriptcore`, `cse`, `dfg`, `addrof`, `fakeobj`, `jitsploitation` |
| **CVEs** | [CVE-2020-9802](https://www.cve.org/CVERecord?id=CVE-2020-9802), [CVE-2020-9870](https://www.cve.org/CVERecord?id=CVE-2020-9870), [CVE-2020-9910](https://www.cve.org/CVERecord?id=CVE-2020-9910) |
| **Série** | [JITSploitation](../../README.pt-BR.md#series-jitsploitation) — parte 1 de 3 · [próxima parte](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md) → |
| **Post original** | https://projectzero.google/2020/09/jitsploitation-one.html |

## Resumo

Série de Samuel Groß: bug CVE-2020-9802 em CSE no JIT do JavaScriptCore levando a out-of-bounds, addrof e fakeobj.

## Checklist de estudo

- [ ] Common-Subexpression Elimination
- [ ] Bugs de JIT
- [ ] addrof/fakeobj

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. <sub>CTF / wargame · avançado</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 158 JITSploitation III: subvertendo control flow](../../posts/2020/158-2020-09-jitsploitation-three.pt-BR.md "JITSploitation III: subvertendo control flow")
- [🔴 159 JITSploitation II: obtendo R/W](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md "JITSploitation II: obtendo R/W")

<details><summary>Seções do post original</summary>

- Introduction
- Common-Subexpression Elimination (CSE)
- The Bug
- Achieving Out-Of-Bounds
- Addrof/Fakeobj
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)

**Blog post / write-up**

- [An introduction to speculative optimization in v8](https://ponyfoo.com/articles/an-introduction-to-speculative-optimization-in-v8)
- [Speculation in javascriptcore](https://webkit.org/blog/10308/speculation-in-javascriptcore/)
- [Revisiting javascriptcore internals boxed vs unboxed browser 0x06](https://liveoverflow.com/revisiting-javascriptcore-internals-boxed-vs-unboxed-browser-0x06/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/156-2020-08-mms-exploit-part-5-defeating-aslr-getting-rce.pt-BR.md) · [Próximo post →](../../posts/2020/158-2020-09-jitsploitation-three.pt-BR.md)
