# 103 · Taking a page from the kernel's book: A TLB issue in mremap()

> **Problema de TLB em mremap() do Linux**

🇺🇸 [Read in English](103-2019-01-taking-page-from-kernels-book-tlb-issue.md)

| | |
|---|---|
| **Data** | 2019-01-17 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~21 min (4762 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Ataques a page tables](../../TOPICS.pt-BR.md#techniques-page-table) |
| **Palavras-chave** | `tlb`, `mremap`, `mm`, `page-cache`, `dirty-cow` |
| **CVEs** | [CVE-2016-5195](https://www.cve.org/CVERecord?id=CVE-2016-5195), [CVE-2017-15588](https://www.cve.org/CVERecord?id=CVE-2017-15588), [CVE-2018-1038](https://www.cve.org/CVERecord?id=CVE-2018-1038), [CVE-2018-18281](https://www.cve.org/CVERecord?id=CVE-2018-18281) |
| **Post original** | https://projectzero.google/2019/01/taking-page-from-kernels-book-tlb-issue.html |

## Resumo

Jann Horn explica bugs de TLB flush tardio em kernels e explora um no mremap() do Linux, que permite acesso a páginas físicas já liberadas, com estratégia via page cache.

## Checklist de estudo

- [ ] TLBs e paging-structure caches
- [ ] Bugs de memory management (Dirty COW etc.)
- [ ] Page allocator e reuso de páginas
- [ ] Forçar reload de page cache e escolher página vítima

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 137 Mitigações também são superfície de ataque](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.pt-BR.md "Mitigações também são superfície de ataque")
- [🔴 151 The core of Apple is PPL](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md "The core of Apple is PPL")

<details><summary>Seções do post original</summary>

- Introduction: Bugs in Memory Management code
- Introduction: TLBs and paging-structure caches
- Linux: mremap() TLB flush too late
- The bug
- Locks and preemption
- The page allocator
- Exploit strategy
- Forcing page cache reloads
- Picking a victim page
- Putting it together
- Timeline
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Intel Optimization Reference Manual](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-optimization-manual.pdf)
- [Revanc ir cs 77](https://www.cs.vu.nl/~herbertb/download/papers/revanc_ir-cs-77.pdf)
- [Lcjp13 ishimatsu](https://events.static.linuxfound.org/sites/events/files/lcjp13_ishimatsu.pdf)
- [arxiv.org/abs/1710.00551](https://arxiv.org/abs/1710.00551)

**Talk / slides / vídeo**

- [are coming (YouTube)](https://www.youtube.com/watch?v=BxJm-Ujipcg)

**Blog post / write-up**

- [CVE-2018-1038](http://blog.frizk.net/2018/03/total-meltdown.html)
- [Golang data races to break memory safety](https://blog.stalkr.net/2015/04/golang-data-races-to-break-memory-safety.html)
- [Software Optimization Guides](https://developer.amd.com/resources/developer-guides-manuals/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/102-2018-12-on-vbscript.pt-BR.md) · [Próximo post →](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.pt-BR.md)
