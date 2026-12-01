# 024 · What is a "good" memory corruption vulnerability?

> **O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)**

🇺🇸 [Read in English](024-2015-06-what-is-good-memory-corruption.md)

| | |
|---|---|
| **Data** | 2015-06-26 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~10 min (2375 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Confiabilidade de exploits](../../TOPICS.pt-BR.md#techniques-exploit-reliability) |
| **Palavras-chave** | `flash`, `theory`, `bug-quality` |
| **Post original** | https://projectzero.google/2015/06/what-is-good-memory-corruption.html |

## Resumo

Início de série sobre quais tipos de memory corruption permitem exploits 100% confiáveis, usando um bug do Flash (bug 324) como exemplo de exploit tradicional que nunca é totalmente confiável.

## Checklist de estudo

- [ ] Confiabilidade de exploits
- [ ] Classes de bugs e seu "valor" para o atacante
- [ ] Heap overflow linear vs. outras primitivas
- [ ] Fatores de não-determinismo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 002 pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md "pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)")
- [🟡 005 The poisoned NUL byte, edição 2014](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.pt-BR.md "The poisoned NUL byte, edição 2014")
- [🟡 006 Explorando CVE-2014-0556 no Flash](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.pt-BR.md "Explorando CVE-2014-0556 no Flash")
- [🔴 015 Explorando CVE-2015-0318 no Flash (PCRE)](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.pt-BR.md "Explorando CVE-2015-0318 no Flash (PCRE)")

## Leia depois (posts posteriores que citam este)

- [🟡 026 From inter to intra: ganhando confiabilidade (parte 2/4)](../../posts/2015/026-2015-07-from-inter-to-intra-gaining-reliability.pt-BR.md "From inter to intra: ganhando confiabilidade (parte 2/4)")
- [🟡 128 SockPuppet: exploit de kernel para iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md "SockPuppet: exploit de kernel para iOS 12.4")
- [🟡 234 Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md "Breaking the Sound Barrier I: fuzzing CoreAudio via Mach messages")

## Referências externas citadas

**Blog post / write-up**

- [Exploiting 64 bit linux like boss](http://scarybeastsecurity.blogspot.com/2013/02/exploiting-64-bit-linux-like-boss.html)
- [MWR Infosecurity’s blog post](https://labs.mwrinfosecurity.com/blog/2013/04/19/mwr-labs-pwn2own-2013-write-up---webkit-exploit/)
- [Cve 2015 3105 flash up to 1700188 and](http://malware.dontneedcoffee.com/2015/06/cve-2015-3105-flash-up-to-1700188-and.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.pt-BR.md) · [Próximo post →](../../posts/2015/025-2015-07-when-int-is-new-short.pt-BR.md)
