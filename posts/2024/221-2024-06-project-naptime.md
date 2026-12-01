# 221 · Project Naptime: Evaluating Offensive Security Capabilities of Large Language Models

🇧🇷 [Leia em português](221-2024-06-project-naptime.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-06-20 |
| **Author** | Sergei Glazunov and Mark Brand |
| **Reading time** | ~24 min (5413 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Libraries, compilers & AI tooling](../../TOPICS.md#components-toolchain) |
| **Bug classes** | [Heap overflow](../../TOPICS.md#bug_classes-heap-overflow) |
| **Techniques** | [AI-assisted research](../../TOPICS.md#techniques-ai-assisted) |
| **Keywords** | `naptime`, `llm`, `cyberseceval`, `agents` |
| **Series** | [Project Naptime / Big Sleep (AI)](../../README.md#series-naptime-big-sleep) — part 1 of 3 · [next part](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md) → |
| **Original post** | https://projectzero.google/2024/06/project-naptime.html |

## Summary

A framework for LLMs to do vulnerability research based on principles (space for reasoning, interactive environment, tools, verification, sampling), greatly improving CyberSecEval 2 results.

## Study checklist

- [ ] Principles for security agents
- [ ] Tools: debugger, code browser, Python
- [ ] Evaluation on buffer overflow/memory corruption

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read next (later posts that cite this one)

- [🟡 225 From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.md "From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code")

<details><summary>Sections of the original post</summary>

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

## External references cited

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
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.md) · [Next post →](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.md)
