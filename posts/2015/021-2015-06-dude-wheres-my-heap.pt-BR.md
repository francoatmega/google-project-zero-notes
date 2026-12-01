# 021 · Dude, where’s my heap?

> **Dude, where's my heap? (bypass de High Entropy ASLR)**

🇺🇸 [Read in English](021-2015-06-dude-wheres-my-heap.md)

| | |
|---|---|
| **Data** | 2015-06-15 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~10 min (2380 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass), [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming) |
| **Palavras-chave** | `internet-explorer`, `heap-spray`, `high-entropy-aslr` |
| **Post original** | https://projectzero.google/2015/06/dude-wheres-my-heap.html |

## Resumo

Ivan Fratric mostra como contornar a High Entropy Bottom-Up Randomization do Windows 8 no Internet Explorer 64-bit e voltar a ter heap spray em endereço previsível.

## Checklist de estudo

- [ ] Heap spraying em browsers
- [ ] High Entropy ASLR no Windows 64-bit
- [ ] Bypass para obter endereços previsíveis
- [ ] Resposta do vendor e colisão de bugs

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- The Issue
- Description of the Exploit
- Reproducing the Issue
- Vendor response
- Potential collision with HP Security Research
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [High Entropy Bottom-Up Randomization](https://media.blackhat.com/bh-us-12/Briefings/M_Miller/BH_US_12_Miller_Exploit_Mitigation_Slides.pdf)

**Blog post / write-up**

- [MemoryProtector](http://blog.fortinet.com/post/is-use-after-free-exploitation-dead-the-new-ie-memory-protector-will-tell-you)
- [Web performance when millisecond resolution just isn t enough](http://blogs.msdn.com/b/ie/archive/2012/10/19/web-performance-when-millisecond-resolution-just-isn-t-enough.aspx)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/020-2015-05-in-console-able.pt-BR.md) · [Próximo post →](../../posts/2015/022-2015-06-owning-internet-printing-case-study-in.pt-BR.md)
