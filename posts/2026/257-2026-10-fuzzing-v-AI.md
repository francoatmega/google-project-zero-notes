# Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines

> **Fuzzers vs. IA: Fuzzilli vs. BigSleep**

| Campo | Valor |
|---|---|
| Nº | 257 |
| Data | 2026-10-27 |
| Autor | Samuel Groß |
| Tamanho | ~6529 palavras (~28 min de leitura) |
| Tags | `AI`, `fuzzing`, `V8` |
| Link | https://projectzero.google/2026/10/fuzzing-v-AI.html |

## Resumo

Comparação no V8: BigSleep achou mais bugs que o Fuzzilli (45 vs 37) com 25% de sobreposição; análise de memorização, dificuldade e componentes.

## Tópicos para estudar

- [ ] Ferramentas complementares
- [ ] Metodologia de comparação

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Chrome stronger with every update](https://blog.google/security/chrome-stronger-with-every-update/)
- [Gemini 3 6 flash](https://deepmind.google/models/model-cards/gemini-3-6-flash)
- [Pointer compression](https://v8.dev/blog/pointer-compression)


## Posts do Project Zero citados neste post

- [225 — From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code](../2024/225-2024-11-from-naptime-to-big-sleep.md)

---
[⬅ Voltar ao índice](../../README.md)
