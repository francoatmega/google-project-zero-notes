# Prática e ferramentas

🇺🇸 [Read in English](PRACTICE.md)

[Início](README.pt-BR.md) · [Trilhas de estudo](TRACKS.pt-BR.md) · [Índice por tema](TOPICS.pt-BR.md) · **Prática e ferramentas** · [Referências](REFERENCES.pt-BR.md) · [Glossário](GLOSSARY.pt-BR.md)

Catálogo curado à mão de CTFs, labs, cursos, leituras e ferramentas. Cada post recomenda as entradas que combinam com sua classe de bug, técnica e plataforma. Só entram links verificados manualmente — a associação é automática, o catálogo não.

## CTFs e wargames

| Recurso | Nível | Descrição | Recomendado em |
|---|---|---|:-:|
| [ROP Emporium](https://ropemporium.com/) | 🟢 Iniciante | Série graduada de desafios que ensinam return-oriented programming, um conceito por vez. | 2 posts |
| [CTFtime](https://ctftime.org/) | 🟢 Iniciante | Calendário de CTFs e arquivo de write-ups — busque pela classe de bug que você está estudando. | 0 posts |
| [pwnable.kr](http://pwnable.kr/) | 🟡 Intermediário | Wargame permanente com desafios de pwn do nível iniciante ao muito difícil. | 2 posts |
| [pwnable.tw](https://pwnable.tw/) | 🔴 Avançado | Wargame permanente mais difícil, focado em exploração de heap e glibc moderna. | 3 posts |
| [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) | 🔴 Avançado | Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. | 9 posts |
| [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) | 🔴 Avançado | Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. | 10 posts |

## Labs e exercícios

| Recurso | Nível | Descrição | Recomendado em |
|---|---|---|:-:|
| [Exploit Education (Phoenix, Nebula, Fusion)](https://exploit.education/) | 🟢 Iniciante | VMs prontas com níveis de stack, heap, format string e bugs lógicos em Linux. | 2 posts |
| [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) | 🟢 Iniciante | Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. | 19 posts |
| [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) | 🟢 Iniciante | Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. | 16 posts |
| [how2heap (shellphish)](https://github.com/shellphish/how2heap) | 🟡 Intermediário | Programas pequenos e executáveis que demonstram cada técnica clássica de exploração do heap da glibc. | 3 posts |
| [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) | 🟡 Intermediário | Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. | 17 posts |
| [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) | 🟡 Intermediário | Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. | 29 posts |
| [SafeSide (Google)](https://github.com/google/safeside) | 🟡 Intermediário | Demonstrações pequenas e executáveis de vazamentos por execução especulativa no estilo Spectre. | 4 posts |
| [rowhammer-test (Google)](https://github.com/google/rowhammer-test) | 🟡 Intermediário | O programa original usado para testar se máquinas sofrem bit flips por rowhammer. | 1 posts |

## Cursos

| Recurso | Nível | Descrição | Recomendado em |
|---|---|---|:-:|
| [pwn.college](https://pwn.college/) | 🟢 Iniciante | Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. | 97 posts |
| [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) | 🟢 Iniciante | Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. | 25 posts |
| [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) | 🟢 Iniciante | Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. | 79 posts |
| [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) | 🟢 Iniciante | Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. | 9 posts |
| [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) | 🟡 Intermediário | Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. | 27 posts |
| [The Fuzzing Book](https://www.fuzzingbook.org/) | 🟡 Intermediário | Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. | 10 posts |

## Leituras

| Recurso | Nível | Descrição | Recomendado em |
|---|---|---|:-:|
| [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) | 🟢 Iniciante | Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. | 24 posts |
| [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) | 🟡 Intermediário | Série clássica que resolve um desafio de kernel adicionando uma mitigação por vez (SMEP, SMAP, KPTI, KASLR). | 3 posts |
| [xairy/linux-kernel-exploitation](https://github.com/xairy/linux-kernel-exploitation) | 🟡 Intermediário | Índice curado e sempre atualizado de write-ups, técnicas e desafios de CTF de exploração do kernel Linux. | 0 posts |
| [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) | 🟡 Intermediário | Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. | 15 posts |
| [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) | 🟡 Intermediário | Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. | 12 posts |
| [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) | 🟡 Intermediário | Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. | 14 posts |
| [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) | 🟡 Intermediário | Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). | 18 posts |
| [*OS Internals (Jonathan Levin)](https://newosxbook.com/) | 🟡 Intermediário | Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. | 25 posts |
| [macOS-iOS-system-security (curated list)](https://github.com/houjingyi233/macOS-iOS-system-security) | 🟡 Intermediário | Lista curada de write-ups, talks e exploits de macOS/iOS agrupados por componente. | 0 posts |
| [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) | 🟡 Intermediário | Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. | 23 posts |
| [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) | 🔴 Avançado | Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. | 13 posts |
| [Connor McGarr's blog](https://connormcgarr.github.io/) | 🔴 Avançado | Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). | 18 posts |
| [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) | 🔴 Avançado | Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. | 18 posts |
| [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) | 🔴 Avançado | Os papers originais de Meltdown e Spectre, FAQ e links para PoCs. | 4 posts |

## Ferramentas

| Recurso | Nível | Descrição | Recomendado em |
|---|---|---|:-:|
| [like-dbg](https://github.com/0xricksanchez/like-dbg) | 🟡 Intermediário | Framework em Docker para compilar qualquer versão do kernel Linux e depurá-la no QEMU com GDB — ideal para reproduzir bugs. | 1 posts |
| [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) | 🟡 Intermediário | Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. | 10 posts |
| [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) | 🟡 Intermediário | Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. | 41 posts |
| [OleView.NET](https://github.com/tyranid/oleviewdotnet) | 🟡 Intermediário | Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. | 10 posts |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | 🟡 Intermediário | O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. | 7 posts |
| [OSS-Fuzz](https://google.github.io/oss-fuzz/) | 🟡 Intermediário | Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. | 15 posts |
| [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) | 🔴 Avançado | Framework em C para patchear firmware de chips Wi-Fi Broadcom — prática com o firmware atacado em Over The Air. | 10 posts |
| [syzkaller](https://github.com/google/syzkaller) | 🔴 Avançado | Fuzzer de kernel coverage-guided do Google; o dashboard (syzbot) é uma fonte gratuita de bugs reais de kernel para analisar. | 1 posts |

## Ferramentas do Project Zero

Do [github.com/googleprojectzero](https://github.com/googleprojectzero). Repositórios arquivados continuam úteis como referência.

| Repositório | O que é | Posts relacionados |
|---|---|---|
| [fuzzilli](https://github.com/googleprojectzero/fuzzilli) | Fuzzer coverage-guided de engines JavaScript baseado numa linguagem intermediária (FuzzIL). | [🔴 112](posts/2019/112-2019-05-trashing-flow-of-data.pt-BR.md "Trashing the Flow of Data (TurboFan)"), [🟢 161](posts/2020/161-2020-10-announcing-fuzzilli-research-grant.pt-BR.md "Programa de bolsas de pesquisa do Fuzzilli"), [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md "Fuzzing de engines JS fechados com feedback de cobertura"), [🟢 257](posts/2026/257-2026-10-fuzzing-v-AI.pt-BR.md "Fuzzers vs. IA: Fuzzilli vs. BigSleep") |
| [domato](https://github.com/googleprojectzero/domato) | Fuzzer de DOM baseado em gramáticas, também usado para VBScript e outras linguagens. | [🟡 075](posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.pt-BR.md "The Great DOM Fuzz-off of 2017"), [🔴 091](posts/2018/091-2018-10-365-days-later-finding-and-exploiting.pt-BR.md "365 dias depois: bugs no Safari com ferramentas públicas"), [🟡 102](posts/2018/102-2018-12-on-vbscript.pt-BR.md "Sobre o VBScript") |
| [Jackalope](https://github.com/googleprojectzero/Jackalope) | Fuzzer binário coverage-guided para Windows, macOS, Linux e Android (alvos closed source). | [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md "Fuzzing de engines JS fechados com feedback de cobertura"), [🟡 234](posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md "Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages"), [🟡 252](posts/2026/252-2026-03-mutational-grammar-fuzzing.pt-BR.md "Eficácia do fuzzing gramatical mutacional") |
| [TinyInst](https://github.com/googleprojectzero/TinyInst) | Biblioteca leve de instrumentação dinâmica usada para coletar cobertura de código fechado. | [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md "Fuzzing de engines JS fechados com feedback de cobertura"), [🟡 226](posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.pt-BR.md "Fuzzing de kexts macOS em userspace com IDA e TinyInst"), [🟡 234](posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md "Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages") |
| [winafl](https://github.com/googleprojectzero/winafl) | Fork do AFL para fuzzing de binários Windows. | — |
| [sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) | NtObjectManager e ferramentas para analisar sandboxes, tokens, RPC e COM no Windows. | [🟢 042](posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.pt-BR.md "Análise de superfície de ataque de sandboxes Windows"), [🟡 111](posts/2019/111-2019-04-windows-exploitation-tricks-abusing.pt-BR.md "Windows Exploitation Tricks: abusando do debugger user-mode"), [🟡 129](posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md "Chamando servidores RPC locais do Windows via .NET"), [🟡 183](posts/2021/183-2021-08-understanding-network-access-windows-app.pt-BR.md "Acesso à rede em AppContainers Windows") |
| [0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) | Dados e root cause analyses de 0-days explorados in-the-wild. | [🟢 148](posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md "Detection Deficit: 0-days ITW em 2019"), [🟢 149](posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.pt-BR.md "RCAs de 0-days ITW"), [🟡 176](posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md "Déjà vu-lnerability"), [🟢 196](posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021"), [🟢 200](posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora") |
| [p0tools](https://github.com/googleprojectzero/p0tools) | Documentos e ferramentas diversas do Project Zero que acompanham posts do blog. | — |
| [MAccConc](https://github.com/googleprojectzero/MAccConc) | Rastreamento de acessos à memória e injeção de atrasos para testar race conditions. | [🟡 254](posts/2026/254-2026-09-maccconc-race-condition.pt-BR.md "Testando race conditions com tracing e injeção de atraso") |
| [symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) | Ferramentas para testar symbolic links, mount points e oplocks no Windows (arquivado). | [🟡 035](posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10"), [🟡 043](posts/2015/043-2015-12-between-rock-and-hard-link.pt-BR.md "Between a Rock and a Hard Link"), [🟡 055](posts/2016/055-2016-08-a-shadow-of-our-former-self.pt-BR.md "A Shadow of our Former Self (shadow object directories)"), [🟡 073](posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.pt-BR.md "Windows Exploitation Tricks: criação de diretório arbitrário → leitura de arquivo"), [🟡 087](posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.pt-BR.md "Windows Exploitation Tricks: criação de object directory arbitrário → EoP") |
| [bochspwn-reloaded](https://github.com/googleprojectzero/bochspwn-reloaded) | Instrumentação do Bochs que detecta vazamento de memória do kernel (arquivado). | [🟡 084](posts/2018/084-2018-06-detecting-kernel-memory-disclosure.pt-BR.md "Detectando memory disclosure no kernel - whitepaper") |
| [BrokenType](https://github.com/googleprojectzero/BrokenType) | Conjunto de ferramentas de fuzzing de fontes TrueType/OpenType (arquivado). | [🟢 052](posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md "Um ano de fuzzing de fontes no kernel Windows #1 - resultados"), [🟡 054](posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md "Um ano de fuzzing de fontes #2 - técnicas") |
| [functionsimsearch](https://github.com/googleprojectzero/functionsimsearch) | Busca de similaridade de funções binárias com SimHash (arquivado). | [🟡 101](posts/2018/101-2018-12-searching-statically-linked-vulnerable.pt-BR.md "Buscando funções de bibliotecas estaticamente linkadas em binários") |
| [ktrw](https://github.com/googleprojectzero/ktrw) | Debugger de kernel iOS para iPhones de produção (arquivado). | [🔴 126](posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.pt-BR.md "KTRW: construindo um iPhone depurável") |
| [SkCodecFuzzer](https://github.com/googleprojectzero/SkCodecFuzzer) | Harness para fuzzing de codecs de imagem do Skia no Android, usado no Qmage (arquivado). | [🟡 146](posts/2020/146-2020-07-mms-exploit-part-2-effective-fuzzing-qmage.pt-BR.md "Exploit MMS parte 2: fuzzing efetivo do Qmage") |
| [SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) | Fuzzer do stack de rede do XNU rodando em userspace (arquivado). | [🟡 128](posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md "SockPuppet: exploit de kernel para iOS 12.4"), [🟡 180](posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.pt-BR.md "Projetando sockfuzzer: fuzzer de syscalls de rede do XNU") |
| [iOS-messaging-tools](https://github.com/googleprojectzero/iOS-messaging-tools) | Ferramentas para pesquisar a superfície de ataque do iMessage (arquivado). | [🟡 113](posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md "Superfície de ataque totalmente remota do iPhone"), [🔴 131](posts/2020/131-2020-01-remote-iphone-exploitation-part-1.pt-BR.md "iPhone remoto parte 1: CVE-2019-8641 via iMessage") |
