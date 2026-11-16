# The poisoned NUL byte, 2014 edition

> **The poisoned NUL byte, edição 2014**

| Campo | Valor |
|---|---|
| Nº | 005 |
| Data | 2014-08-25 |
| Autor | Chris Evans |
| Tamanho | ~3467 palavras (~15 min de leitura) |
| Tags | `Linux`, `glibc`, `heap`, `off-by-one`, `exploit` |
| Link | https://projectzero.google/2014/08/the-poisoned-nul-byte-2014-edition.html |

## Resumo

Chris Evans revisita o clássico ataque "poisoned NUL byte" (off-by-one que escreve um único 0x00) aplicando-o a um bug real no glibc (descoberto por Tavis Ormandy) e mostrando que ele é explorável para root local em Linux 32-bit, contrariando a ideia de que era inexplorável.

## Tópicos para estudar

- [ ] Off-by-one de NUL byte em heap (malloc chunks)
- [ ] Heap metadata do glibc ptmalloc e consolidação de chunks
- [ ] Exploit local contra binário setuid (pkexec)
- [ ] Heap grooming determinístico e ASLR em 32-bit
- [ ] Lição: "inexplorável" raramente é verdade

---
[⬅ Voltar ao índice](../../README.md)
