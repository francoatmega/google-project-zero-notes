# 238 · From Chrome renderer code exec to kernel with MSG_OOB

> **Do renderer do Chrome ao kernel com MSG_OOB**

🇺🇸 [Read in English](238-2025-08-from-chrome-renderer-code-exec-to-kernel.md)

| | |
|---|---|
| **Data** | 2025-08-08 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~36 min (8208 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `msg-oob`, `unix-sockets`, `chrome-renderer`, `per-cpu` |
| **CVEs** | [CVE-2025-38236](https://www.cve.org/CVERecord?id=CVE-2025-38236) |
| **Post original** | https://projectzero.google/2025/08/from-chrome-renderer-code-exec-to-kernel.html |

## Resumo

Jann Horn acha CVE-2025-38236 em MSG_OOB de sockets UNIX (Linux ≥6.9), alcançável do sandbox do Chrome, e escreve exploit do renderer até o kernel.

## Checklist de estudo

- [ ] MSG_OOB em UNIX stream sockets
- [ ] Primitivas de leitura/escrita
- [ ] Estado per-cpu
- [ ] Redução de superfície do sandbox

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 051 Explorando recursão no kernel Linux](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.pt-BR.md "Explorando recursão no kernel Linux")
- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")
- [🔴 206 Explorando CVE-2022-42703 - o retorno do stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.pt-BR.md "Explorando CVE-2022-42703 - o retorno do stack attack")

<details><summary>Seções do post original</summary>

- Introduction
- Backstory: The feature
- Backstory: The bug, and what led to it
- The initial primitive
- My exploit for this issue
- Discarded strategy for using the write primitive: Pointer increment
- Overall strategy
- Dealing with per-cpu state
- Setting up the read primitive - mostly boring spraying
- Properties of the read primitive
- Locating the kernel image
- Using the read primitive to observe allocator state and other things
- Finding a reallocation target: The magic of CONFIG_RANDOMIZE_KSTACK_OFFSET
- Reallocating a SLUB page as a stack page, with arb-read assistance
- Remaining prerequisites for using the write primitive
- Selecting an OOB overwrite target
- Detecting pipe_write() stack depth
- Letting the reads in the increment primitive see the right data
- Slowing down copy_from_iter()
- Page table control
- Takeaway: Chrome sandbox attack surface
- Takeaway: Esoteric kernel features in core interfaces are an issue for browser sandboxes
- Takeaway: probabilistic mitigations against attackers with arbitrary read
- Takeaway: syzkaller fuzzing and complex data structures
- Takeaway: copy_from_user() delays don’t require FUSE or userfaultfd

</details>

## Referências externas citadas

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/237-2025-07-reporting-transparency.pt-BR.md) · [Próximo post →](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.pt-BR.md)
