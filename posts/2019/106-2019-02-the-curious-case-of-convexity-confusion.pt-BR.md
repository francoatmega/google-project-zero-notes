# 106 · The Curious Case of Convexity Confusion

> **O curioso caso da Convexity Confusion (Skia)**

🇺🇸 [Read in English](106-2019-02-the-curious-case-of-convexity-confusion.md)

| | |
|---|---|
| **Data** | 2019-02-05 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~21 min (4835 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `skia`, `convexity`, `path-rasterisation` |
| **Post original** | https://projectzero.google/2019/02/the-curious-case-of-convexity-confusion.html |

## Resumo

Análise de bug externo no Skia relacionado à classificação de caminhos convexos, explorando como precision issues/convexidade levam a escrita fora dos limites, e variantes.

## Checklist de estudo

- [ ] Rasterização de paths no Skia
- [ ] Convexidade e suposições de segurança
- [ ] Variant analysis

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 085 Drawing Outside the Box: precisão em bibliotecas gráficas](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.pt-BR.md "Drawing Outside the Box: precisão em bibliotecas gráficas")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md) · [Próximo post →](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.pt-BR.md)
