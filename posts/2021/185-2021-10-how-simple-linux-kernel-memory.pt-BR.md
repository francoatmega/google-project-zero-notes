# 185 · How a simple Linux kernel memory corruption bug can lead to complete system compromise

> **Como um bug simples de memory corruption no Linux leva ao comprometimento total**

🇺🇸 [Read in English](185-2021-10-how-simple-linux-kernel-memory.md)

| | |
|---|---|
| **Data** | 2021-10-19 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~53 min (12093 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Cross-cache / reuso de páginas](../../TOPICS.pt-BR.md#techniques-cross-cache), [Ataques a page tables](../../TOPICS.pt-BR.md#techniques-page-table) |
| **Palavras-chave** | `tty`, `debian`, `slab-virtual`, `mitigations-analysis` |
| **Post original** | https://projectzero.google/2021/10/how-simple-linux-kernel-memory.html |

## Resumo

Jann Horn explora um locking bug (tty) no Debian e analisa, etapa por etapa, que mitigações atuais e potenciais teriam parado o ataque.

## Checklist de estudo

- [ ] Race/locking bug → UAF
- [ ] Page-level reuse (cross-cache)
- [ ] Análise de mitigações (SLAB_VIRTUAL etc.)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 017 Explorando o bug DRAM rowhammer para ganhar privilégios de kernel](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.pt-BR.md "Explorando o bug DRAM rowhammer para ganhar privilégios de kernel")
- [🔴 051 Explorando recursão no kernel Linux](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.pt-BR.md "Explorando recursão no kernel Linux")
- [🔴 090 Bug de invalidação de cache na gerência de memória do Linux](../../posts/2018/090-2018-09-a-cache-invalidation-bug-in-linux.pt-BR.md "Bug de invalidação de cache na gerência de memória do Linux")
- [🔴 137 Mitigações também são superfície de ataque](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.pt-BR.md "Mitigações também são superfície de ataque")
- [🔴 151 The core of Apple is PPL](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md "The core of Apple is PPL")

## Leia depois (posts posteriores que citam este)

- [🟢 205 Mind the Gap (patch gap)](../../posts/2022/205-2022-11-mind-the-gap.pt-BR.md "Mind the Gap (patch gap)")
- [🔴 206 Explorando CVE-2022-42703 - o retorno do stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.pt-BR.md "Explorando CVE-2022-42703 - o retorno do stack attack")
- [🔴 213 MTE na prática, parte 3: o kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md "MTE na prática, parte 3: o kernel")
- [🔴 238 Do renderer do Chrome ao kernel com MSG_OOB](../../posts/2025/238-2025-08-from-chrome-renderer-code-exec-to-kernel.pt-BR.md "Do renderer do Chrome ao kernel com MSG_OOB")
- [🔴 239 Vazamento de ponteiros via estruturas indexadas por ponteiro](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.pt-BR.md "Vazamento de ponteiros via estruturas indexadas por ponteiro")

<details><summary>Seções do post original</summary>

- An analysis of current and potential kernel security mitigations
- Introduction
- Background for the bug
- The bug
- Attack stages
- Attack stage: Freeing the object with multiple dangling references
- Discarded attack idea: Directly exploiting the UAF at the SLUB level
- Attack stage: Freeing the object's page to the page allocator
- Attack stage: Reallocating the victim page as a pagetable
- Defence
- Against bugs being reachable: Attack surface reduction
- Against bugs in source code: Compile-time locking validation
- Against bugs in source code: Global static locking analysis
- Against exploit primitives: Attack primitive reduction via syscall restrictions
- Against oops-based oracles: Lockout or panic on crash
- Against UAF access: Deterministic UAF mitigation
- Against UAF access: Probabilistic UAF mitigation; pointer leaks
- Against freeing SLUB pages: Preventing virtual address reuse beyond the slab
- After reallocation as pagetable: Structure layout randomization
- Control Flow Integrity
- Making important data readonly
- Conclusion
- TL;DR

</details>

## Referências externas citadas

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)

**Talk / slides / vídeo**

- [Christoph Lameter's slab allocator overview talk from 2014](https://events.static.linuxfound.org/sites/events/files/slides/slaballocators.pdf)
- [LSSNA 2020 Jann Horn UAF Mitigation](https://static.sched.com/hosted_files/lssna2020/0b/LSSNA_2020_Jann_Horn_UAF_Mitigation.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=uE1w0Mxldwk)

**Blog post / write-up**

- [Security things in linux v5 7](https://outflux.net/blog/archives/2020/09/21/security-things-in-linux-v5-7/#v5.7-slub)
- [Introduction to memory unsafety for vps of engineering](https://alexgaynor.net/2019/aug/12/introduction-to-memory-unsafety-for-vps-of-engineering/)
- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Bpf portability and co re](https://facebookmicrosites.github.io/bpf/blog/2020/02/19/bpf-portability-and-co-re.html)
- [Microsoft's Checked C project](https://www.microsoft.com/en-us/research/project/checked-c/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md) · [Próximo post →](../../posts/2021/186-2021-10-using-kerberos-for-authentication-relay.pt-BR.md)
