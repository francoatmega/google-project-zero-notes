# Taking a page from the kernel's book: A TLB issue in mremap()

> **Problema de TLB em mremap() do Linux**

| Campo | Valor |
|---|---|
| Nº | 103 |
| Data | 2019-01-17 |
| Autor | Jann Horn |
| Tamanho | ~4762 palavras (~21 min de leitura) |
| Tags | `Linux kernel`, `TLB`, `mm`, `exploit` |
| Link | https://projectzero.google/2019/01/taking-page-from-kernels-book-tlb-issue.html |

## Resumo

Jann Horn explica bugs de TLB flush tardio em kernels e explora um no mremap() do Linux, que permite acesso a páginas físicas já liberadas, com estratégia via page cache.

## Tópicos para estudar

- [ ] TLBs e paging-structure caches
- [ ] Bugs de memory management (Dirty COW etc.)
- [ ] Page allocator e reuso de páginas
- [ ] Forçar reload de page cache e escolher página vítima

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Intel Optimization Reference Manual](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-optimization-manual.pdf)
- [Revanc ir cs 77](https://www.cs.vu.nl/~herbertb/download/papers/revanc_ir-cs-77.pdf)
- [Lcjp13 ishimatsu](https://events.static.linuxfound.org/sites/events/files/lcjp13_ishimatsu.pdf)
- [arxiv.org/abs/1710.00551](https://arxiv.org/abs/1710.00551)

**Talk / Slides / Vídeo**

- [are coming (YouTube)](https://www.youtube.com/watch?v=BxJm-Ujipcg)

**Blog post / Write-up**

- [CVE-2018-1038](http://blog.frizk.net/2018/03/total-meltdown.html)
- [Golang data races to break memory safety](https://blog.stalkr.net/2015/04/golang-data-races-to-break-memory-safety.html)
- [Software Optimization Guides](https://developer.amd.com/resources/developer-guides-manuals/)


---
[⬅ Voltar ao índice](../../README.md)
