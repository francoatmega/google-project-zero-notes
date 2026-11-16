# Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages

> **Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages**

| Campo | Valor |
|---|---|
| Nº | 234 |
| Data | 2025-05-09 |
| Autor | Dillon Franke |
| Tamanho | ~6336 palavras (~28 min de leitura) |
| Tags | `macOS`, `CoreAudio`, `fuzzing`, `Mach` |
| Link | https://projectzero.google/2025/05/breaking-sound-barrier-part-i-fuzzing.html |

## Resumo

"Knowledge-driven fuzzing" do coreaudiod via Mach messages com harness direto e Jackalope/TinyInst, encontrando type confusion e double free.

## Tópicos para estudar

- [ ] Escolher alvo e vetor de ataque
- [ ] Harness direto vs. interprocess
- [ ] MIG handlers e dyld shared cache
- [ ] Instrumentação com Jackalope

<details><summary>Seções do post original</summary>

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [D2T1%20 %20Summer%20of%20Fuzz%20 %20MacOS%20 %20Jeremy%20Brown](https://conference.hitb.org/hitbsecconf2021sin/materials/D2T1%2520-%2520Summer%2520of%2520Fuzz%2520-%2520MacOS%2520-%2520Jeremy%2520Brown.pdf#page=11)
- [OffensiveCon Talk from 2019](https://youtu.be/xzG0pLM4Q64)

**Blog post / Write-up**

- [Pwn2own 2018 exploit development](https://blog.ret2.io/2018/06/05/pwn2own-2018-exploit-development/)
- [Xnu ipc i mach messages](https://dmcyk.xyz/post/xnu_ipc_i_mach_messages/)
- [Dyld shared cache extractor](https://github.com/keith/dyld-shared-cache-extractor)
- [Out-of-line (OOL) data](https://dmcyk.xyz/post/xnu_ipc_iii_ool_data/)
- [Audit tokens explained](https://knight.sc/reverse%20engineering/2020/03/20/audit-tokens-explained.html)
- [M Newtonsoft Json JsonConvert DeserializeObject 1](https://www.newtonsoft.com/json/help/html/M_Newtonsoft_Json_JsonConvert_DeserializeObject__1.htm)


## Posts do Project Zero citados neste post

- [024 — What is a "good" memory corruption vulnerability?](../2015/024-2015-06-what-is-good-memory-corruption.md)
- [058 — task_t considered harmful](../2016/058-2016-10-taskt-considered-harmful.md)
- [119 — In-the-wild iOS Exploit Chain 2](../2019/119-2019-08-in-wild-ios-exploit-chain-2.md)

---
[⬅ Voltar ao índice](../../README.md)
