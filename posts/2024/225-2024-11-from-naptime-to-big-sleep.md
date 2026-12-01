# 225 · From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code

🇧🇷 [Leia em português](225-2024-11-from-naptime-to-big-sleep.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-11-01 |
| **Author** | the Big Sleep team |
| **Reading time** | ~11 min (2454 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Libraries, compilers & AI tooling](../../TOPICS.md#components-toolchain) |
| **Bug classes** | [Stack overflow](../../TOPICS.md#bug_classes-stack-overflow) |
| **Techniques** | [AI-assisted research](../../TOPICS.md#techniques-ai-assisted), [Variant analysis](../../TOPICS.md#techniques-variant-analysis) |
| **Keywords** | `big-sleep`, `llm`, `sqlite`, `deepmind` |
| **Series** | [Project Naptime / Big Sleep (AI)](../../README.md#series-naptime-big-sleep) — part 2 of 3 · ← [previous part](../../posts/2024/221-2024-06-project-naptime.md) · [next part](../../posts/2026/257-2026-10-fuzzing-v-AI.md) → |
| **Original post** | https://projectzero.google/2024/10/from-naptime-to-big-sleep.html |

## Summary

Big Sleep (PZ + DeepMind) finds an exploitable stack buffer underflow in SQLite before release, the first real unknown bug found by an AI agent.

## Study checklist

- [ ] Variant analysis with LLMs
- [ ] SQLite and the bug found
- [ ] Comparison with fuzzing

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. <sub>course · beginner</sub>

## Read first

- [🟡 221 Project Naptime: Evaluating Offensive Security Capabilities of Large Language Models](../../posts/2024/221-2024-06-project-naptime.md "Project Naptime: Evaluating Offensive Security Capabilities of Large Language Models")

## Read next (later posts that cite this one)

- [🟢 257 Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines](../../posts/2026/257-2026-10-fuzzing-v-AI.md "Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines")

<details><summary>Sections of the original post</summary>

- Trajectory Highlights
- What about Fuzzing?
- Conclusion
- The Big Sleep Team

</details>

## External references cited

**Blog post / write-up**

- [Post asc sqlite](https://team-atlanta.github.io/blog/post-asc-sqlite/)
- [0 days exploited wild 2022](https://blog.google/threat-analysis-group/0-days-exploited-wild-2022/%23:~:text=Over%252040%2525%2520of%2520the%25200%252Ddays%2520discovered%2520were%2520variants%2520of%2520previously%2520reported%2520vulnerabilities)
- [Michal Zalewski’s blog post on fuzzing SQLite](https://lcamtuf.blogspot.com/2015/04/finding-bugs-in-sqlite-easy-way.html)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md) · [Next post →](../../posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.md)
