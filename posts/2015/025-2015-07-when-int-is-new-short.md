# When ‘int’ is the new ‘short’

> **Quando 'int' é o novo 'short'**

| Campo | Valor |
|---|---|
| Nº | 025 |
| Data | 2015-07-07 |
| Autor | Mark Brand |
| Tamanho | ~1022 palavras (~4 min de leitura) |
| Tags | `Chrome`, `integer truncation` |
| Link | https://projectzero.google/2015/07/when-int-is-new-short.html |

## Resumo

Bug no Chrome causado pelo design da API IOBuffer, que usa int para tamanhos: truncamento de inteiros em buffers grandes leva a overflow.

## Tópicos para estudar

- [ ] Integer truncation (size_t → int)
- [ ] Design de APIs como fonte de bugs
- [ ] Network stack do Chrome

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Chrome sandbox part 1 of 3 overview](http://blog.azimuthsecurity.com/2010/05/chrome-sandbox-part-1-of-3-overview.html)
- [Tale of two pwnies part 1](http://blog.chromium.org/2012/05/tale-of-two-pwnies-part-1.html)
- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)


## Posts do Project Zero citados neste post

- [002 — pwn4fun Spring 2014 - Safari - Part I](../2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md)

---
[⬅ Voltar ao índice](../../README.md)
