# 225 · From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code

> **Do Naptime ao Big Sleep: LLM acha bug real**

🇺🇸 [Read in English](225-2024-11-from-naptime-to-big-sleep.md)

| | |
|---|---|
| **Data** | 2024-11-01 |
| **Autor** | the Big Sleep team |
| **Tempo de leitura** | ~11 min (2454 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Bibliotecas, compiladores e ferramentas de IA](../../TOPICS.pt-BR.md#components-toolchain) |
| **Classes de bug** | [Stack overflow](../../TOPICS.pt-BR.md#bug_classes-stack-overflow) |
| **Técnicas** | [Pesquisa assistida por IA](../../TOPICS.pt-BR.md#techniques-ai-assisted), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `big-sleep`, `llm`, `sqlite`, `deepmind` |
| **Série** | [Project Naptime / Big Sleep (IA)](../../README.pt-BR.md#series-naptime-big-sleep) — parte 2 de 3 · ← [parte anterior](../../posts/2024/221-2024-06-project-naptime.pt-BR.md) · [próxima parte](../../posts/2026/257-2026-10-fuzzing-v-AI.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/10/from-naptime-to-big-sleep.html |

## Resumo

O Big Sleep (PZ + DeepMind) encontra um stack buffer underflow explorável no SQLite antes do release, primeiro bug real desconhecido achado por agente de IA.

## Checklist de estudo

- [ ] Variant analysis com LLM
- [ ] SQLite e bug encontrado
- [ ] Comparação com fuzzing

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 221 Project Naptime: capacidades ofensivas de LLMs](../../posts/2024/221-2024-06-project-naptime.pt-BR.md "Project Naptime: capacidades ofensivas de LLMs")

## Leia depois (posts posteriores que citam este)

- [🟢 257 Fuzzers vs. IA: Fuzzilli vs. BigSleep](../../posts/2026/257-2026-10-fuzzing-v-AI.pt-BR.md "Fuzzers vs. IA: Fuzzilli vs. BigSleep")

<details><summary>Seções do post original</summary>

- Trajectory Highlights
- What about Fuzzing?
- Conclusion
- The Big Sleep Team

</details>

## Referências externas citadas

**Blog post / write-up**

- [Post asc sqlite](https://team-atlanta.github.io/blog/post-asc-sqlite/)
- [0 days exploited wild 2022](https://blog.google/threat-analysis-group/0-days-exploited-wild-2022/%23:~:text=Over%252040%2525%2520of%2520the%25200%252Ddays%2520discovered%2520were%2520variants%2520of%2520previously%2520reported%2520vulnerabilities)
- [Michal Zalewski’s blog post on fuzzing SQLite](https://lcamtuf.blogspot.com/2015/04/finding-bugs-in-sqlite-easy-way.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md) · [Próximo post →](../../posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.pt-BR.md)
