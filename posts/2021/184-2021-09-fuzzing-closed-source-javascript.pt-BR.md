# 184 · Fuzzing Closed-Source JavaScript Engines with Coverage Feedback

> **Fuzzing de engines JS fechados com feedback de cobertura**

🇺🇸 [Read in English](184-2021-09-fuzzing-closed-source-javascript.md)

| | |
|---|---|
| **Data** | 2021-09-14 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~13 min (2978 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `fuzzilli`, `tinyinst`, `jackalope`, `jscript9`, `closed-source-fuzzing` |
| **CVEs** | [CVE-2021-26419](https://www.cve.org/CVERecord?id=CVE-2021-26419), [CVE-2021-31959](https://www.cve.org/CVERecord?id=CVE-2021-31959), [CVE-2021-34480](https://www.cve.org/CVERecord?id=CVE-2021-34480) |
| **Post original** | https://projectzero.google/2021/09/fuzzing-closed-source-javascript.html |

## Resumo

Ivan Fratric combina Fuzzilli + TinyInst e fuzzing por gramática com cobertura para fuzzar engines fechados (jscript9), com resultados.

## Checklist de estudo

- [ ] Instrumentação binária (TinyInst)
- [ ] Fuzzilli com alvos closed-source
- [ ] Grammar-based mutation

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Fuzzer coverage-guided de engines JavaScript baseado numa linguagem intermediária (FuzzIL).
- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Fuzzer binário coverage-guided para Windows, macOS, Linux e Android (alvos closed source).
- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Biblioteca leve de instrumentação dinâmica usada para coletar cobertura de código fechado.

## Leia depois (posts posteriores que citam este)

- [🟡 252 Eficácia do fuzzing gramatical mutacional](../../posts/2026/252-2026-03-mutational-grammar-fuzzing.pt-BR.md "Eficácia do fuzzing gramatical mutacional")

<details><summary>Seções do post original</summary>

- Introduction or “when you can’t beat them, join them”
- Approach 1: Fuzzilli + TinyInst
- Approach 2: Grammar-based mutation fuzzing with Jackalope
- Results
- Limitations and improvement ideas
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [OffensiveCon talk](https://www.youtube.com/watch?v=OHjq9Y66yfc)

**Blog post / write-up**

- [The future of internet explorer on windows 10 is in microsoft edge](https://blogs.windows.com/windowsexperience/2021/05/19/the-future-of-internet-explorer-on-windows-10-is-in-microsoft-edge/)
- [Swift cmake examples](https://github.com/compnerd/swift-cmake-examples)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/183-2021-08-understanding-network-access-windows-app.pt-BR.md) · [Próximo post →](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md)
