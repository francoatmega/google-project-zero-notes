# 252 · On the Effectiveness of Mutational Grammar Fuzzing

> **Eficácia do fuzzing gramatical mutacional**

🇺🇸 [Read in English](252-2026-03-mutational-grammar-fuzzing.md)

| | |
|---|---|
| **Data** | 2026-03-05 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~8 min (1943 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `grammar-fuzzing`, `coverage`, `corpus-diversity` |
| **Post original** | https://projectzero.google/2026/03/mutational-grammar-fuzzing.html |

## Resumo

Mais cobertura não significa mais bugs, e fuzzing gramatical tende a gerar amostras grandes; propõe solução simples.

## Checklist de estudo

- [ ] Coverage-guided grammar fuzzing
- [ ] Problemas de corpus
- [ ] Melhorias práticas

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Fuzzer binário coverage-guided para Windows, macOS, Linux e Android (alvos closed source).

## Leia antes

- [🟡 184 Fuzzing de engines JS fechados com feedback de cobertura](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md "Fuzzing de engines JS fechados com feedback de cobertura")

<details><summary>Seções do post original</summary>

- Issue #1: More coverage does not mean more bugs
- Issue #2: Mutational grammar fuzzing tends to produce samples that are very similar
- A simple solution?
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [XSLT implementations in web browsers](https://www.youtube.com/watch?v=U1kc7fcF5Ao)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/251-2026-02-gphfh-deep-dive.pt-BR.md) · [Próximo post →](../../posts/2026/253-2026-05-pixel-10-exploit.pt-BR.md)
