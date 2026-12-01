# 234 · Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages

> **Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages**

🇺🇸 [Read in English](234-2025-05-breaking-sound-barrier-part-i-fuzzing.md)

| | |
|---|---|
| **Data** | 2025-05-09 |
| **Autor** | Dillon Franke |
| **Tempo de leitura** | ~26 min (6043 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion), [Double free](../../TOPICS.pt-BR.md#bug_classes-double-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `coreaudiod`, `mach-messages`, `mig`, `jackalope`, `tinyinst`, `knowledge-driven-fuzzing` |
| **CVEs** | [CVE-2024-54529](https://www.cve.org/CVERecord?id=CVE-2024-54529) |
| **Série** | [Breaking the Sound Barrier (CoreAudio)](../../README.pt-BR.md#series-sound-barrier) — parte 1 de 2 · [próxima parte](../../posts/2026/249-2026-01-sound-barrier-2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2025/05/breaking-sound-barrier-part-i-fuzzing.html |

## Resumo

"Knowledge-driven fuzzing" do coreaudiod via Mach messages com harness direto e Jackalope/TinyInst, encontrando type confusion e double free.

## Checklist de estudo

- [ ] Escolher alvo e vetor de ataque
- [ ] Harness direto vs. interprocess
- [ ] MIG handlers e dyld shared cache
- [ ] Instrumentação com Jackalope

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope) — Fuzzer binário coverage-guided para Windows, macOS, Linux e Android (alvos closed source).
- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Biblioteca leve de instrumentação dinâmica usada para coletar cobertura de código fechado.

## Leia antes

- [🟡 024 O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md "O que é uma 'boa' vulnerabilidade de memory corruption? (parte 1/4)")
- [🔴 058 task_t considered harmful](../../posts/2016/058-2016-10-taskt-considered-harmful.pt-BR.md "task_t considered harmful")
- [🔴 119 Cadeia de exploits iOS ITW 2](../../posts/2019/119-2019-08-in-wild-ios-exploit-chain-2.pt-BR.md "Cadeia de exploits iOS ITW 2")

## Leia depois (posts posteriores que citam este)

- [🔴 249 Breaking the Sound Barrier II: explorando CVE-2024-54529](../../posts/2026/249-2026-01-sound-barrier-2.pt-BR.md "Breaking the Sound Barrier II: explorando CVE-2024-54529")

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

## Referências externas citadas

**Talk / slides / vídeo**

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
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md) · [Próximo post →](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md)
