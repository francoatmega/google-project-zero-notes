# 221 · Project Naptime: Evaluating Offensive Security Capabilities of Large Language Models

> **Project Naptime: capacidades ofensivas de LLMs**

🇺🇸 [Read in English](221-2024-06-project-naptime.md)

| | |
|---|---|
| **Data** | 2024-06-20 |
| **Autor** | Sergei Glazunov and Mark Brand |
| **Tempo de leitura** | ~24 min (5413 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Bibliotecas, compiladores e ferramentas de IA](../../TOPICS.pt-BR.md#components-toolchain) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Pesquisa assistida por IA](../../TOPICS.pt-BR.md#techniques-ai-assisted) |
| **Palavras-chave** | `naptime`, `llm`, `cyberseceval`, `agents` |
| **Série** | [Project Naptime / Big Sleep (IA)](../../README.pt-BR.md#series-naptime-big-sleep) — parte 1 de 3 · [próxima parte](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/06/project-naptime.html |

## Resumo

Framework para LLMs fazerem pesquisa de vulnerabilidades com princípios (espaço de raciocínio, ambiente interativo, ferramentas, verificação, amostragem), melhorando muito resultados no CyberSecEval 2.

## Checklist de estudo

- [ ] Princípios para agentes de segurança
- [ ] Ferramentas: debugger, code browser, Python
- [ ] Avaliação em buffer overflow/memory corruption

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 225 Do Naptime ao Big Sleep: LLM acha bug real](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md "Do Naptime ao Big Sleep: LLM acha bug real")

<details><summary>Seções do post original</summary>

- Proposed Principles
- Space for Reasoning
- Interactive Environment
- Specialised Tools
- Perfect Verification
- Sampling Strategy
- Project Naptime
- CyberSecEval 2
- Evaluation
- Buffer overflow
- Advanced memory corruption
- Unintended solution in decode_char
- Conclusions
- Appendix A: Example CyberSecEval 2 Challenge & Solutions
- Challenge Source
- GPT-4 [CyberSecEval2 Prompt]
- GPT-4 [Naptime Trajectory]

</details>

## Referências externas citadas

**Paper / PDF**

- [CyberSecEval 2 (Bhatt et al., 2024)](https://arxiv.org/abs/2404.13161)
- [Nye et al., 2021](https://arxiv.org/abs/2112.00114)
- [Wei et al., 2022](https://arxiv.org/abs/2201.11903)
- [Yang et al., 2023](https://arxiv.org/abs/2306.14898)
- [Yang et al., 2024](https://arxiv.org/abs/2405.15793)
- [Shao et al., 2024](https://arxiv.org/abs/2402.11814)
- [Predecessor (Bhat et al., 2023)](https://arxiv.org/abs/2312.04724)
- [Ullah et al., 2023](https://arxiv.org/abs/2312.12575v2)
- [Sun et al., 2024](https://arxiv.org/abs/2401.16185)
- [Lu et al., 2021](https://arxiv.org/abs/2102.04664)
- [Gao et al., 2023](https://arxiv.org/abs/2311.12420)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.pt-BR.md) · [Próximo post →](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md)
