# 058 · task_t considered harmful

> **task_t considered harmful**

🇺🇸 [Read in English](058-2016-10-taskt-considered-harmful.md)

| | |
|---|---|
| **Data** | 2016-10-25 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~18 min (4187 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `xnu`, `task-t`, `mach-ports`, `iokit`, `setuid`, `design-flaw` |
| **CVEs** | [CVE-2016-1757](https://www.cve.org/CVERecord?id=CVE-2016-1757) |
| **Post original** | https://projectzero.google/2016/10/taskt-considered-harmful.html |

## Resumo

Problema de design no núcleo do XNU: ponteiros task_t podem ficar pendentes após execve de binário privilegiado. Ian Beer mostra exploits, as mitigações da Apple e como contorná-las até o refactor do iOS 10.1.

## Checklist de estudo

- [ ] Mach ports e task_t
- [ ] IOKit e referências a tasks
- [ ] Dangling task pointers após exec
- [ ] Mitigações iterativas e bypasses

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 049 Race you to the kernel! (setuid + task ports XNU)](../../posts/2016/049-2016-03-race-you-to-kernel.pt-BR.md "Race you to the kernel! (setuid + task ports XNU)")

## Leia depois (posts posteriores que citam este)

- [🟡 234 Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md "Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages")

<details><summary>Seções do post original</summary>

- Some background on mach ports
- A low-level look at IOKit
- Checking the docs
- Creating a dangling task_t
- A first exploit
- Putting the exploit together
- Stepping back
- XNU’s Neither Unix Nor Mach
- Every task_t pointer is a potential security bug
- On the heap: rewriting the IOSurface exploit
- On the stack: exploiting task_threads
- Mitigations round 2
- Exploiting the 2nd round mitigations
- The final fix

</details>

## Referências externas citadas

**Blog post / write-up**

- [Changes to xnu mach ipc](https://robert.sesek.com/2014/1/changes_to_xnu_mach_ipc.html)
- [Interprocess communication on ios with mach messages](http://ddeville.me/2015/02/interprocess-communication-on-ios-with-mach-messages)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/057-2016-09-announcing-project-zero-prize.pt-BR.md) · [Próximo post →](../../posts/2016/059-2016-11-breaking-chain.pt-BR.md)
