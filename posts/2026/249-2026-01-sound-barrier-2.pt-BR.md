# 249 · Breaking the Sound Barrier, Part II: Exploiting CVE-2024-54529

> **Breaking the Sound Barrier II: explorando CVE-2024-54529**

🇺🇸 [Read in English](249-2026-01-sound-barrier-2.md)

| | |
|---|---|
| **Data** | 2026-01-30 |
| **Autor** | Dillon Franke, Google Information Security Engineering, 20% time on Project Zero |
| **Tempo de leitura** | ~13 min (2887 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion), [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `coreaudiod`, `corefoundation`, `cfstring`, `plists`, `sound-barrier` |
| **CVEs** | [CVE-2024-54529](https://www.cve.org/CVERecord?id=CVE-2024-54529), [CVE-2025-31235](https://www.cve.org/CVERecord?id=CVE-2025-31235) |
| **Série** | [Breaking the Sound Barrier (CoreAudio)](../../README.pt-BR.md#series-sound-barrier) — parte 2 de 2 · ← [parte anterior](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md) |
| **Post original** | https://projectzero.google/2026/01/sound-barrier-2.html |

## Resumo

Exploração da type confusion no coreaudiod: forçar OOB reads, memória não inicializada e heap feng shui com property lists.

## Checklist de estudo

- [ ] Type confusion em CoreFoundation
- [ ] Heap feng shui com plists
- [ ] Ferramentas de exploração no macOS

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 234 Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md "Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages")

<details><summary>Seções do post original</summary>

- The Vulnerability: A Quick Recap
- Understanding the Objective
- Initial Exploitation Attempts and the CFString Hurdle
- Tools of the Trade
- Forcing Out-of-Bounds Reads on the Heap
- A Glimmer of Hope: Uninitialized Memory in the ngne Object
- The Tricky Constraint
- A New Exploitation Strategy
- Heap Feng Shui with Property Lists
- Freeing the Data
- Reusing the Freed Data in an ngne Object
- A New Hope: Startup ngne Objects
- Loading Into Memory on Startup
- Updated Exploitation Strategy
- Validating the Approach
- Building the ROP Chain
- Demo
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/248-2026-01-windows-administrator-protection.pt-BR.md) · [Próximo post →](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md)
