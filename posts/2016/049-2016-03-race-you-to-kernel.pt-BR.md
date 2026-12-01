# 049 · Race you to the kernel!

> **Race you to the kernel! (setuid + task ports XNU)**

🇺🇸 [Read in English](049-2016-03-race-you-to-kernel.md)

| | |
|---|---|
| **Data** | 2016-03-22 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~6 min (1384 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `xnu`, `task-port`, `setuid`, `execve`, `entitlements`, `kextload` |
| **CVEs** | [CVE-2016-1757](https://www.cve.org/CVERecord?id=CVE-2016-1757) |
| **Post original** | https://projectzero.google/2016/03/race-you-to-kernel.html |

## Resumo

Corrida no XNU ao executar binário setuid: o task port antigo é invalidado tarde, permitindo manipular a memória de um processo euid 0; estende para obter qualquer entitlement e carregar kext não assinada.

## Checklist de estudo

- [ ] Task ports e controle de processos no XNU
- [ ] Race window no execve de setuid
- [ ] Entitlements e code signing
- [ ] Patch de kextload

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 058 task_t considered harmful](../../posts/2016/058-2016-10-taskt-considered-harmful.pt-BR.md "task_t considered harmful")

<details><summary>Seções do post original</summary>

- Task Ports
- execve
- Somethings not right there…
- Building a reliable exploit
- Going further: codesigning and entitlements
- Patching kextload

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.pt-BR.md) · [Próximo post →](../../posts/2016/050-2016-03-life-after-isolated-heap.pt-BR.md)
