# 193 · FORCEDENTRY: Sandbox Escape

🇧🇷 [Leia em português](193-2022-03-forcedentry-sandbox-escape.pt-BR.md)

| | |
|---|---|
| **Date** | 2022-03-31 |
| **Author** | Ian Beer |
| **Reading time** | ~14 min (3215 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Sandbox](../../TOPICS.md#components-sandbox) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Sandbox escape](../../TOPICS.md#techniques-sandbox-escape) |
| **Keywords** | `forcedentry`, `nso`, `nspredicate`, `nsexpression`, `nsxpc` |
| **Series** | [FORCEDENTRY (NSO iMessage exploit)](../../README.md#series-forcedentry) — part 2 of 2 · ← [previous part](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md) |
| **Original post** | https://projectzero.google/2022/03/forcedentry-sandbox-escape.html |

## Summary

Second part: the sandbox escape via NSPredicate/NSExpression and NSXPC, allowing arbitrary code to be evaluated in a process outside IMTranscoderAgent.

## Study checklist

- [ ] NSPredicate/NSExpression as a language
- [ ] NSXPC
- [ ] Logic instead of memory corruption

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. <sub>reading · intermediate</sub>

## Read first

- [🟡 113 The Fully Remote Attack Surface of the iPhone](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.md "The Fully Remote Attack Surface of the iPhone")
- [🔴 133 Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.md "Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution")
- [🔴 189 A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.md "A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution")

## Read next (later posts that cite this one)

- [🟢 196 The More You Know, The More You Know You Don’t Know](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know")
- [🔴 199 The curious tale of a fake Carrier.app](../../posts/2022/199-2022-06-curious-case-carrier-app.md "The curious tale of a fake Carrier.app")
- [🔴 216 An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.md "An analysis of an in-the-wild iOS Safari WebContent to GPU Process exploit")
- [🔴 232 Blasting Past Webp](../../posts/2025/232-2025-03-blasting-past-webp.md "Blasting Past Webp")

<details><summary>Sections of the original post</summary>

- An observation
- NSExpression NSPredicate NSExpression
- A tale of two parts
- Covering tracks
- NSXPC
- Grep to the rescue
- Parsing vs Evaluation
- Old techniques, new tricks
- Finding a voice
- Predicated Sections
- Payload 2
- Expression 1
- Expression 2
- Expression 3
- Expression 4
- Expression 5
- Expression 6
- End of the line
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Login summer19 03 serebryany](https://www.usenix.org/system/files/login/articles/login_summer19_03_serebryany.pdf)

**Blog post / write-up**

- [See no eval runtime code execution objc](https://blog.chichou.me/2021/01/16/see-no-eval-runtime-code-execution-objc/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.md) · [Next post →](../../posts/2022/194-2022-04-cve-2021-30737-xerubs-2021-ios-asn1.md)
