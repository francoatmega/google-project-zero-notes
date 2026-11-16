# How a simple Linux kernel memory corruption bug can lead to complete system compromise

> **Como um bug simples de memory corruption no Linux leva ao comprometimento total**

| Campo | Valor |
|---|---|
| Nº | 185 |
| Data | 2021-10-19 |
| Autor | Jann Horn |
| Tamanho | ~12114 palavras (~53 min de leitura) |
| Tags | `Linux kernel`, `UAF`, `mitigações` |
| Link | https://projectzero.google/2021/10/how-simple-linux-kernel-memory.html |

## Resumo

Jann Horn explora um locking bug (tty) no Debian e analisa, etapa por etapa, que mitigações atuais e potenciais teriam parado o ataque.

## Tópicos para estudar

- [ ] Race/locking bug → UAF
- [ ] Page-level reuse (cross-cache)
- [ ] Análise de mitigações (SLAB_VIRTUAL etc.)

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)

**Talk / Slides / Vídeo**

- [Christoph Lameter's slab allocator overview talk from 2014](https://events.static.linuxfound.org/sites/events/files/slides/slaballocators.pdf)
- [LSSNA 2020 Jann Horn UAF Mitigation](https://static.sched.com/hosted_files/lssna2020/0b/LSSNA_2020_Jann_Horn_UAF_Mitigation.pdf)
- [recording (YouTube)](https://www.youtube.com/watch?v=uE1w0Mxldwk)

**Blog post / Write-up**

- [Security things in linux v5 7](https://outflux.net/blog/archives/2020/09/21/security-things-in-linux-v5-7/#v5.7-slub)
- [Introduction to memory unsafety for vps of engineering](https://alexgaynor.net/2019/aug/12/introduction-to-memory-unsafety-for-vps-of-engineering/)
- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Bpf portability and co re](https://facebookmicrosites.github.io/bpf/blog/2020/02/19/bpf-portability-and-co-re.html)
- [Microsoft's Checked C project](https://www.microsoft.com/en-us/research/project/checked-c/)


## Posts do Project Zero citados neste post

- [017 — Exploiting the DRAM rowhammer bug to gain kernel privileges](../2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.md)
- [051 — Exploiting Recursion in the Linux Kernel](../2016/051-2016-06-exploiting-recursion-in-linux-kernel.md)
- [090 — A cache invalidation bug in Linux memory management](../2018/090-2018-09-a-cache-invalidation-bug-in-linux.md)
- [137 — Mitigations are attack surface, too](../2020/137-2020-02-mitigations-are-attack-surface-too.md)
- [151 — The core of Apple is PPL: Breaking the XNU kernel's kernel](../2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md)

---
[⬅ Voltar ao índice](../../README.md)
