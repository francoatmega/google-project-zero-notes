# 050 · Life After the Isolated Heap

> **Life After the Isolated Heap (Flash)**

🇺🇸 [Read in English](050-2016-03-life-after-isolated-heap.md)

| | |
|---|---|
| **Data** | 2016-03-28 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~14 min (3267 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory) |
| **Técnicas** | [Isolamento de heap](../../TOPICS.pt-BR.md#techniques-heap-isolation), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `flash`, `isolated-heap` |
| **CVEs** | [CVE-2016-0984](https://www.cve.org/CVERecord?id=CVE-2016-0984), [CVE-2016-0998](https://www.cve.org/CVERecord?id=CVE-2016-0998) |
| **Post original** | https://projectzero.google/2016/03/life-after-isolated-heap.html |

## Resumo

Natalie escreve exploit envolvendo dois bugs encontrados após a introdução do Isolated Heap do Flash, para medir o impacto dessa mitigação sobre use-after-frees.

## Checklist de estudo

- [ ] Isolated heap / partitioning
- [ ] Explorar UAF quando tipos são isolados
- [ ] Combinar bugs para contornar mitigações

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- The Isolated Heap
- CVE-2016-0998
- CVE-2016-0984
- Putting it all together
- What’s in the buffer
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Smashing the heap with vector Li](https://0b3dcaf9-a-62cb3a1a-s-sites.googlegroups.com/site/zerodayresearch/smashing_the_heap_with_vector_Li.pdf?attachauth=ANoY7cqJuxIdzdr9r2FUBjPwrbRuEiRHkb93MO3MKyOJSXWISkoMK0Swma6ODx4OC1ZqzMxcQDI7MzSVSR9whu6tYH_DKIRxxRYPeuXC1fYVI6fz2VNVHUJnL4MxYX8emXsHaQ8Ec9etfNGff3KtUdw5X-QfZ7QtYs5b0fBFy5Z-MBXrxU9WZlFFXLkoCcrHeU0WVoj-OFNX_p6cqmkQgCLiHc8Wg6RQhnZu8N_9Nrl32jOuxqHfmT3INnoH33FWadmLL5uFMiCx&attredirects=0)

**Blog post / write-up**

- [Heap isolation](https://blogs.adobe.com/security/tag/heap-isolation)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/049-2016-03-race-you-to-kernel.pt-BR.md) · [Próximo post →](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.pt-BR.md)
