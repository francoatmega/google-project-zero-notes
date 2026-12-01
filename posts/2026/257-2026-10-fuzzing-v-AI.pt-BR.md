# 257 · Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines

> **Fuzzers vs. IA: Fuzzilli vs. BigSleep**

🇺🇸 [Read in English](257-2026-10-fuzzing-v-AI.md)

| | |
|---|---|
| **Data** | 2026-10-27 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~28 min (6529 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Pesquisa assistida por IA](../../TOPICS.pt-BR.md#techniques-ai-assisted) |
| **Palavras-chave** | `fuzzilli`, `big-sleep`, `v8`, `llm` |
| **Série** | [Project Naptime / Big Sleep (IA)](../../README.pt-BR.md#series-naptime-big-sleep) — parte 3 de 3 · ← [parte anterior](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md) |
| **Post original** | https://projectzero.google/2026/10/fuzzing-v-AI.html |

## Resumo

Comparação no V8: BigSleep achou mais bugs que o Fuzzilli (45 vs 37) com 25% de sobreposição; análise de memorização, dificuldade e componentes.

## Checklist de estudo

- [ ] Ferramentas complementares
- [ ] Metodologia de comparação

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Fuzzer coverage-guided de engines JavaScript baseado numa linguagem intermediária (FuzzIL).

## Leia antes

- [🟡 225 Do Naptime ao Big Sleep: LLM acha bug real](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md "Do Naptime ao Big Sleep: LLM acha bug real")

<details><summary>Seções do post original</summary>

- Summary
- Introduction
- Part 1: Production Statistics
- Part 2: Overlap
- Bugtracker Overlap
- Overlap Experiment
- Memorization
- Difficulty
- Components
- Prompting
- Summary
- Part 3: Shape of Bugs
- BigSleep: Chrome Bug 449760249 (October 2025)
- Background: TDZ and Hole Check Elision
- The Original Vulnerability
- Discovery of the Variant
- Proof of Concept
- BigSleep: Chrome Bug 443765373 (September 2025)
- Background: Exception handling in V8
- The Bug
- Fuzzilli: Chrome Bug 40076141 (November 2023)
- Background: Value Representation in V8
- The Testcase
- The Graph Builder
- The MaglevPhiRepresentationSelector

</details>

## Referências externas citadas

**Blog post / write-up**

- [Chrome stronger with every update](https://blog.google/security/chrome-stronger-with-every-update/)
- [Gemini 3 6 flash](https://deepmind.google/models/model-cards/gemini-3-6-flash)
- [Pointer compression](https://v8.dev/blog/pointer-compression)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/256-2026-10-emergency-patching.pt-BR.md) · [Próximo post →](../../posts/2026/258-2026-11-disclosure-policy.pt-BR.md)
