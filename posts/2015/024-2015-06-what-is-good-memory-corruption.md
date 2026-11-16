# What is a "good" memory corruption vulnerability?

> **O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)**

| Campo | Valor |
|---|---|
| Nº | 024 |
| Data | 2015-06-26 |
| Autor | Chris Evans |
| Tamanho | ~2375 palavras (~10 min de leitura) |
| Tags | `teoria`, `exploit reliability`, `Flash` |
| Link | https://projectzero.google/2015/06/what-is-good-memory-corruption.html |

## Resumo

Início de série sobre quais tipos de memory corruption permitem exploits 100% confiáveis, usando um bug do Flash (bug 324) como exemplo de exploit tradicional que nunca é totalmente confiável.

## Tópicos para estudar

- [ ] Confiabilidade de exploits
- [ ] Classes de bugs e seu "valor" para o atacante
- [ ] Heap overflow linear vs. outras primitivas
- [ ] Fatores de não-determinismo

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Exploiting 64 bit linux like boss](http://scarybeastsecurity.blogspot.com/2013/02/exploiting-64-bit-linux-like-boss.html)
- [MWR Infosecurity’s blog post](https://labs.mwrinfosecurity.com/blog/2013/04/19/mwr-labs-pwn2own-2013-write-up---webkit-exploit/)
- [Cve 2015 3105 flash up to 1700188 and](http://malware.dontneedcoffee.com/2015/06/cve-2015-3105-flash-up-to-1700188-and.html)


## Posts do Project Zero citados neste post

- [002 — pwn4fun Spring 2014 - Safari - Part I](../2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md)
- [005 — The poisoned NUL byte, 2014 edition](../2014/005-2014-08-the-poisoned-nul-byte-2014-edition.md)
- [006 — Exploiting CVE-2014-0556 in Flash](../2014/006-2014-09-exploiting-cve-2014-0556-in-flash.md)
- [015 — (^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)](015-2015-02-exploitingscve-2015-0318sinsflash.md)

---
[⬅ Voltar ao índice](../../README.md)
