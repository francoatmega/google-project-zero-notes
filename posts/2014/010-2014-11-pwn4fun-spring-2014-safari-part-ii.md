# pwn4fun Spring 2014 - Safari - Part II

> **pwn4fun 2014 Safari - Parte II (kernel/sandbox)**

| Campo | Valor |
|---|---|
| Nº | 010 |
| Data | 2014-11-24 |
| Autor | Ian Beer |
| Tamanho | ~5285 palavras (~23 min de leitura) |
| Tags | `macOS`, `kernel`, `IOKit`, `sandbox`, `Mach`, `ROP` |
| Link | https://projectzero.google/2014/11/pwn4fun-spring-2014-safari-part-ii.html |

## Resumo

Continuação do exploit do Safari: explica o modelo de processos e sandbox do OS X, fundamentos de Mach/IOKit/BSD, e explora um driver de GPU que confiava num ponteiro de objeto C++ vindo do usuário, usando ponteiros do registro IOKit para quebrar KASLR e um ROP de kernel que roda Calculator como root.

## Tópicos para estudar

- [ ] Sandbox.kext e políticas de sandbox (MACF)
- [ ] Mach IPC: portas, mensagens, MIG
- [ ] IOKit: user clients, external methods
- [ ] Ponteiro de vtable controlado pelo usuário no kernel
- [ ] KASLR bypass via registro IOKit
- [ ] Kernel ROP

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [The Apple Sandbox BHDC2011 Paper](http://reverse.put.as/wp-content/uploads/2011/06/The-Apple-Sandbox-BHDC2011-Paper.pdf)
- [Meder Kydyraliev Mining Mach Services within OS X Sandbox](http://2013.zeronights.org/includes/docs/Meder_Kydyraliev_-_Mining_Mach_Services_within_OS_X_Sandbox.pdf)
- [Apple Sandbox Guide v1.0](http://reverse.put.as/wp-content/uploads/2011/09/Apple-Sandbox-Guide-v1.0.pdf)
- [KUNCExecute](http://phrack.org/issues/66/16.html)

**Talk / Slides / Vídeo**

- [Find your own ios kernel bug](http://www.slideshare.net/inggmartinez/find-your-own-ios-kernel-bug)

**Blog post / Write-up**

- [Smep what is it and how to beat it on linux](http://vulnfactory.org/blog/2011/06/05/smep-what-is-it-and-how-to-beat-it-on-linux/)
- [Disarming the ios kernel](http://winocm.com/technical/2014/05/30/disarming-the-ios-kernel/)


## Posts do Project Zero citados neste post

- [002 — pwn4fun Spring 2014 - Safari - Part I](002-2014-07-pwn4fun-spring-2014-safari-part-i.md)

---
[⬅ Voltar ao índice](../../README.md)
