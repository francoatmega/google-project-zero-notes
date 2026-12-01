# 010 · pwn4fun Spring 2014 - Safari - Part II

> **pwn4fun 2014 Safari - Parte II (kernel/sandbox)**

🇺🇸 [Read in English](010-2014-11-pwn4fun-spring-2014-safari-part-ii.md)

| | |
|---|---|
| **Data** | 2014-11-24 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~23 min (5285 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `iokit`, `mach`, `mig`, `sandbox-kext`, `macf`, `pwn4fun` |
| **CVEs** | [CVE-2014-1372](https://www.cve.org/CVERecord?id=CVE-2014-1372), [CVE-2014-1373](https://www.cve.org/CVERecord?id=CVE-2014-1373), [CVE-2014-1376](https://www.cve.org/CVERecord?id=CVE-2014-1376), [CVE-2014-1377](https://www.cve.org/CVERecord?id=CVE-2014-1377), [CVE-2014-1379](https://www.cve.org/CVERecord?id=CVE-2014-1379), [CVE-2014-4394](https://www.cve.org/CVERecord?id=CVE-2014-4394), [CVE-2014-4395](https://www.cve.org/CVERecord?id=CVE-2014-4395), [CVE-2014-4398](https://www.cve.org/CVERecord?id=CVE-2014-4398) |
| **Série** | [pwn4fun Safari](../../README.pt-BR.md#series-pwn4fun-safari) — parte 2 de 2 · ← [parte anterior](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md) |
| **Post original** | https://projectzero.google/2014/11/pwn4fun-spring-2014-safari-part-ii.html |

## Resumo

Continuação do exploit do Safari: explica o modelo de processos e sandbox do OS X, fundamentos de Mach/IOKit/BSD, e explora um driver de GPU que confiava num ponteiro de objeto C++ vindo do usuário, usando ponteiros do registro IOKit para quebrar KASLR e um ROP de kernel que roda Calculator como root.

## Checklist de estudo

- [ ] Sandbox.kext e políticas de sandbox (MACF)
- [ ] Mach IPC: portas, mensagens, MIG
- [ ] IOKit: user clients, external methods
- [ ] Ponteiro de vtable controlado pelo usuário no kernel
- [ ] KASLR bypass via registro IOKit
- [ ] Kernel ROP

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>

## Leia antes

- [🔴 002 pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md "pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)")

## Leia depois (posts posteriores que citam este)

- [🟡 014 A Token's Tale - por que escrevemos PoCs](../../posts/2015/014-2015-02-a-tokens-tale.pt-BR.md "A Token's Tale - por que escrevemos PoCs")

<details><summary>Seções do post original</summary>

- TL;DR
- Overview of part I
- Safari process model
- OS X sandboxing primitives
- Sandbox.kext and the OS X sandbox policy_ops
- Enumerating the attack surface of a sandboxed process
- Broadly speaking there are two aspects to consider when enumerating the attack surface reachable from within a particular sandbox on OS X:
- OS X kernel fundamentals
- BSD
- Mach
- IOKit
- Mach IPC
- Messages, ports and queues
- Mach messages
- Out-of-line memory
- Bi-directional messages
- Bootstrapping Mach IPC
- Launchd
- MIG
- IOKit
- Putting all that together
- Writing an IOKit fuzzer
- DYLD interposing
- IntelAccelerator bug
- SMEP/SMAP

</details>

## Referências externas citadas

**Paper / PDF**

- [The Apple Sandbox BHDC2011 Paper](http://reverse.put.as/wp-content/uploads/2011/06/The-Apple-Sandbox-BHDC2011-Paper.pdf)
- [Meder Kydyraliev Mining Mach Services within OS X Sandbox](http://2013.zeronights.org/includes/docs/Meder_Kydyraliev_-_Mining_Mach_Services_within_OS_X_Sandbox.pdf)
- [Apple Sandbox Guide v1.0](http://reverse.put.as/wp-content/uploads/2011/09/Apple-Sandbox-Guide-v1.0.pdf)
- [KUNCExecute](http://phrack.org/issues/66/16.html)

**Talk / slides / vídeo**

- [Find your own ios kernel bug](http://www.slideshare.net/inggmartinez/find-your-own-ios-kernel-bug)

**Blog post / write-up**

- [Smep what is it and how to beat it on linux](http://vulnfactory.org/blog/2011/06/05/smep-what-is-it-and-how-to-beat-it-on-linux/)
- [Disarming the ios kernel](http://winocm.com/technical/2014/05/30/disarming-the-ios-kernel/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/009-2014-11-project-zero-patch-tuesday-roundup.pt-BR.md) · [Próximo post →](../../posts/2014/011-2014-12-internet-explorer-epm-sandbox-escape.pt-BR.md)
