# Life After the Isolated Heap

> **Life After the Isolated Heap (Flash)**

| Campo | Valor |
|---|---|
| Nº | 050 |
| Data | 2016-03-28 |
| Autor | Natalie Silvanovich |
| Tamanho | ~3267 palavras (~14 min de leitura) |
| Tags | `Flash`, `UAF`, `heap`, `mitigações` |
| Link | https://projectzero.google/2016/03/life-after-isolated-heap.html |

## Resumo

Natalie escreve exploit envolvendo dois bugs encontrados após a introdução do Isolated Heap do Flash, para medir o impacto dessa mitigação sobre use-after-frees.

## Tópicos para estudar

- [ ] Isolated heap / partitioning
- [ ] Explorar UAF quando tipos são isolados
- [ ] Combinar bugs para contornar mitigações

<details><summary>Seções do post original</summary>

- The Isolated Heap
- CVE-2016-0998
- CVE-2016-0984
- Putting it all together
- What’s in the buffer
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Smashing the heap with vector Li](https://0b3dcaf9-a-62cb3a1a-s-sites.googlegroups.com/site/zerodayresearch/smashing_the_heap_with_vector_Li.pdf?attachauth=ANoY7cqJuxIdzdr9r2FUBjPwrbRuEiRHkb93MO3MKyOJSXWISkoMK0Swma6ODx4OC1ZqzMxcQDI7MzSVSR9whu6tYH_DKIRxxRYPeuXC1fYVI6fz2VNVHUJnL4MxYX8emXsHaQ8Ec9etfNGff3KtUdw5X-QfZ7QtYs5b0fBFy5Z-MBXrxU9WZlFFXLkoCcrHeU0WVoj-OFNX_p6cqmkQgCLiHc8Wg6RQhnZu8N_9Nrl32jOuxqHfmT3INnoH33FWadmLL5uFMiCx&attredirects=0)

**Blog post / Write-up**

- [Heap isolation](https://blogs.adobe.com/security/tag/heap-isolation)


---
[⬅ Voltar ao índice](../../README.md)
