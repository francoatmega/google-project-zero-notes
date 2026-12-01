# 088 · The Problems and Promise of WebAssembly

> **Problemas e promessas do WebAssembly**

🇺🇸 [Read in English](088-2018-08-the-problems-and-promise-of-webassembly.md)

| | |
|---|---|
| **Data** | 2018-08-16 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~11 min (2610 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `webassembly`, `wasm` |
| **CVEs** | [CVE-2018-4121](https://www.cve.org/CVERecord?id=CVE-2018-4121), [CVE-2018-4222](https://www.cve.org/CVERecord?id=CVE-2018-4222), [CVE-2018-5093](https://www.cve.org/CVERecord?id=CVE-2018-5093), [CVE-2018-6092](https://www.cve.org/CVERecord?id=CVE-2018-6092) |
| **Post original** | https://projectzero.google/2018/08/the-problems-and-promise-of-webassembly.html |

## Resumo

Visão geral do WebAssembly (módulos, instâncias, execução) e da superfície de ataque, com três vulnerabilidades encontradas nas implementações dos browsers.

## Checklist de estudo

- [ ] Formato e pipeline do WebAssembly
- [ ] Superfície de ataque em engines JS
- [ ] Bugs de implementação

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>

<details><summary>Seções do post original</summary>

- Building WebAssembly
- WebAssembly Modules
- WebAssembly Instances
- Execution
- The Future

</details>

## Referências externas citadas

**Paper / PDF**

- [Apple safari wasm section vuln write up 2018 04 16](https://labs.mwrinfosecurity.com/assets/BlogFiles/apple-safari-wasm-section-vuln-write-up-2018-04-16.pdf)

**Blog post / write-up**

- [High level goals](http://webassembly.org/docs/high-level-goals/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.pt-BR.md) · [Próximo post →](../../posts/2018/089-2018-09-oatmeal-on-universal-cereal-bus.pt-BR.md)
