# 234 · Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages

🇧🇷 [Leia em português](234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md)

| | |
|---|---|
| **Date** | 2025-05-09 |
| **Author** | Dillon Franke |
| **Reading time** | ~26 min (6043 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.md#components-ipc), [Media & image parsing](../../TOPICS.md#components-media), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Type confusion](../../TOPICS.md#bug_classes-type-confusion), [Double free](../../TOPICS.md#bug_classes-double-free) |
| **Techniques** | [Fuzzing](../../TOPICS.md#techniques-fuzzing) |
| **Keywords** | `coreaudiod`, `mach-messages`, `mig`, `jackalope`, `tinyinst`, `knowledge-driven-fuzzing` |
| **CVEs** | [CVE-2024-54529](https://www.cve.org/CVERecord?id=CVE-2024-54529) |
| **Series** | [Breaking the Sound Barrier (CoreAudio)](../../README.md#series-sound-barrier) — part 1 of 2 · [next part](../../posts/2026/249-2026-01-sound-barrier-2.md) → |
| **Original post** | https://projectzero.google/2025/05/breaking-sound-barrier-part-i-fuzzing.html |

## Summary

"Knowledge-driven fuzzing" of coreaudiod via Mach messages with a direct harness and Jackalope/TinyInst, finding a type confusion and a double free.

## Study checklist

- [ ] Choosing a target and attack vector
- [ ] Direct vs. interprocess harness
- [ ] MIG handlers and the dyld shared cache
- [ ] Instrumentation with Jackalope

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. <sub>tool · intermediate</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. <sub>lab · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Binary, coverage-guided fuzzer for Windows, macOS, Linux and Android (closed-source targets).
- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Lightweight dynamic instrumentation library used to collect coverage from closed-source code.

## Read first

- [🟡 024 What is a "good" memory corruption vulnerability?](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md "What is a 'good' memory corruption vulnerability?")
- [🔴 058 task_t considered harmful](../../posts/2016/058-2016-10-taskt-considered-harmful.md "task_t considered harmful")
- [🔴 119 In-the-wild iOS Exploit Chain 2](../../posts/2019/119-2019-08-in-wild-ios-exploit-chain-2.md "In-the-wild iOS Exploit Chain 2")

## Read next (later posts that cite this one)

- [🔴 249 Breaking the Sound Barrier, Part II: Exploiting CVE-2024-54529](../../posts/2026/249-2026-01-sound-barrier-2.md "Breaking the Sound Barrier, Part II: Exploiting CVE-2024-54529")

<details><summary>Sections of the original post</summary>

- The Approach: Knowledge-Driven Fuzzing
- Identify an Attack Vector
- Previous Work and Background
- Choose a Target
- Create a Fuzzing Harness
- Determining an Entry Point
- Option 1: Interprocess Fuzzing
- Option 2: Direct Harness
- Finding the Mach Messager Handler
- The Dyld Shared Cache
- Creating a Basic Fuzzing Harness
- Harvesting Legitimate Mach Messages
- Fuzz and Produce Crashes
- Iterate on the Fuzzing Harness
- Iteration 1: Target Initialization
- Iteration 2: API Call Chaining
- Iteration 3: Mocking Out Buggy/Unneeded Functionality
- Iteration 4: Improving Sample Structure
- Message Handler Syntax Checks
- Out-of-Line (OOL) Message Data
- The Vulnerability
- The Hardware Abstraction Layer (HAL)
- An Intriguing Crash
- What Went Wrong?
- Affected Functions

</details>

## External references cited

**Talk / slides / video**

- [D2T1%20 %20Summer%20of%20Fuzz%20 %20MacOS%20 %20Jeremy%20Brown](https://conference.hitb.org/hitbsecconf2021sin/materials/D2T1%2520-%2520Summer%2520of%2520Fuzz%2520-%2520MacOS%2520-%2520Jeremy%2520Brown.pdf#page=11)
- [OffensiveCon Talk from 2019](https://youtu.be/xzG0pLM4Q64)

**Blog post / write-up**

- [Pwn2own 2018 exploit development](https://blog.ret2.io/2018/06/05/pwn2own-2018-exploit-development/)
- [Xnu ipc i mach messages](https://dmcyk.xyz/post/xnu_ipc_i_mach_messages/)
- [Dyld shared cache extractor](https://github.com/keith/dyld-shared-cache-extractor)
- [Out-of-line (OOL) data](https://dmcyk.xyz/post/xnu_ipc_iii_ool_data/)
- [Audit tokens explained](https://knight.sc/reverse%20engineering/2020/03/20/audit-tokens-explained.html)
- [M Newtonsoft Json JsonConvert DeserializeObject 1](https://www.newtonsoft.com/json/help/html/M_Newtonsoft_Json_JsonConvert_DeserializeObject__1.htm)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.md) · [Next post →](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.md)
