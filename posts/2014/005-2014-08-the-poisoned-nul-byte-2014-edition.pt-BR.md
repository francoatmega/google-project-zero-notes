# 005 · The poisoned NUL byte, 2014 edition

> **The poisoned NUL byte, edição 2014**

🇺🇸 [Read in English](005-2014-08-the-poisoned-nul-byte-2014-edition.md)

| | |
|---|---|
| **Data** | 2014-08-25 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~15 min (3467 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Confiabilidade de exploits](../../TOPICS.pt-BR.md#techniques-exploit-reliability) |
| **Palavras-chave** | `glibc`, `ptmalloc`, `off-by-one`, `poisoned-nul-byte`, `setuid`, `pkexec` |
| **Post original** | https://projectzero.google/2014/08/the-poisoned-nul-byte-2014-edition.html |

## Resumo

Chris Evans revisita o clássico ataque "poisoned NUL byte" (off-by-one que escreve um único 0x00) aplicando-o a um bug real no glibc (descoberto por Tavis Ormandy) e mostrando que ele é explorável para root local em Linux 32-bit, contrariando a ideia de que era inexplorável.

## Checklist de estudo

- [ ] Off-by-one de NUL byte em heap (malloc chunks)
- [ ] Heap metadata do glibc ptmalloc e consolidação de chunks
- [ ] Exploit local contra binário setuid (pkexec)
- [ ] Heap grooming determinístico e ASLR em 32-bit
- [ ] Lição: "inexplorável" raramente é verdade

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [how2heap (shellphish)](https://github.com/shellphish/how2heap) — Programas pequenos e executáveis que demonstram cada técnica clássica de exploração do heap da glibc. <sub>lab · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 006 Explorando CVE-2014-0556 no Flash](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.pt-BR.md "Explorando CVE-2014-0556 no Flash")
- [🔴 017 Explorando o bug DRAM rowhammer para ganhar privilégios de kernel](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.pt-BR.md "Explorando o bug DRAM rowhammer para ganhar privilégios de kernel")
- [🟡 018 Domando a wild copy: Parallel Thread Corruption](../../posts/2015/018-2015-03-taming-wild-copy-parallel-thread.pt-BR.md "Domando a wild copy: Parallel Thread Corruption")
- [🟡 024 O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md "O que é uma 'boa' vulnerabilidade de memory corruption? (parte 1/4)")
- [🔴 061 Exploit do Chrome OS: one byte overflow e symlinks](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.pt-BR.md "Exploit do Chrome OS: one byte overflow e symlinks")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/004-2014-08-what-does-pointer-look-like-anyway.pt-BR.md) · [Próximo post →](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.pt-BR.md)
