# Taming the wild copy: Parallel Thread Corruption

> **Domando a wild copy: Parallel Thread Corruption**

| Campo | Valor |
|---|---|
| Nº | 018 |
| Data | 2015-03-19 |
| Autor | Chris Evans |
| Tamanho | ~2237 palavras (~10 min de leitura) |
| Tags | `Linux`, `heap`, `race`, `exploit` |
| Link | https://projectzero.google/2015/03/taming-wild-copy-parallel-thread.html |

## Resumo

Mostra como explorar "wild copies" (memcpy com tamanho gigante, que parece só DoS) usando corrupção concorrente por outra thread antes do crash, aplicado a um bug real no Flash.

## Tópicos para estudar

- [ ] Wild copy / memcpy com length negativo
- [ ] Corrida entre a cópia e outra thread que usa os dados corrompidos
- [ ] Exemplo histórico do Apache chunked encoding (2002)
- [ ] Técnicas para evitar o segfault da cópia

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [This GIAC paper](http://www.giac.org/paper/gcih/361/port-80-apache-http-daemon-exploit/103818)
- [Eglibc exec.txt](http://sebug.net/paper/Exploits-Archives/2012-exploits/1208-exploits/eglibc-exec.txt)

**Blog post / Write-up**

- [CESA 2006 004](http://scary.beasts.org/security/CESA-2006-004.html)


## Posts do Project Zero citados neste post

- [002 — pwn4fun Spring 2014 - Safari - Part I](../2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.md)
- [005 — The poisoned NUL byte, 2014 edition](../2014/005-2014-08-the-poisoned-nul-byte-2014-edition.md)
- [015 — (^Exploiting)\s*(CVE-2015-0318)\s*(in)\s*(Flash$)](015-2015-02-exploitingscve-2015-0318sinsflash.md)

---
[⬅ Voltar ao índice](../../README.md)
