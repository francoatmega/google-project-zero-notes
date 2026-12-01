# 018 · Taming the wild copy: Parallel Thread Corruption

> **Domando a wild copy: Parallel Thread Corruption**

🇺🇸 [Read in English](018-2015-03-taming-wild-copy-parallel-thread.md)

| | |
|---|---|
| **Data** | 2015-03-19 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~10 min (2237 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Confiabilidade de exploits](../../TOPICS.pt-BR.md#techniques-exploit-reliability), [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `wild-copy`, `memcpy`, `flash`, `threads` |
| **Post original** | https://projectzero.google/2015/03/taming-wild-copy-parallel-thread.html |

## Resumo

Mostra como explorar "wild copies" (memcpy com tamanho gigante, que parece só DoS) usando corrupção concorrente por outra thread antes do crash, aplicado a um bug real no Flash.

## Checklist de estudo

- [ ] Wild copy / memcpy com length negativo
- [ ] Corrida entre a cópia e outra thread que usa os dados corrompidos
- [ ] Exemplo histórico do Apache chunked encoding (2002)
- [ ] Técnicas para evitar o segfault da cópia

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 002 pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md "pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)")
- [🟡 005 The poisoned NUL byte, edição 2014](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.pt-BR.md "The poisoned NUL byte, edição 2014")
- [🔴 015 Explorando CVE-2015-0318 no Flash (PCRE)](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.pt-BR.md "Explorando CVE-2015-0318 no Flash (PCRE)")

## Leia depois (posts posteriores que citam este)

- [🟡 027 Mitigações de exploit no Flash 18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.pt-BR.md "Mitigações de exploit no Flash 18.0.0.209")

## Referências externas citadas

**Paper / PDF**

- [This GIAC paper](http://www.giac.org/paper/gcih/361/port-80-apache-http-daemon-exploit/103818)
- [Eglibc exec.txt](http://sebug.net/paper/Exploits-Archives/2012-exploits/1208-exploits/eglibc-exec.txt)

**Blog post / write-up**

- [CESA 2006 004](http://scary.beasts.org/security/CESA-2006-004.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/017-2015-03-exploiting-dram-rowhammer-bug-to-gain.pt-BR.md) · [Próximo post →](../../posts/2015/019-2015-04-a-tale-of-two-exploits.pt-BR.md)
