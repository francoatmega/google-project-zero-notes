# Pointer leaks through pointer-keyed data structures

> **Vazamento de ponteiros via estruturas indexadas por ponteiro**

| Campo | Valor |
|---|---|
| Nº | 239 |
| Data | 2025-09-26 |
| Autor | Jann Horn |
| Tamanho | ~3430 palavras (~15 min de leitura) |
| Tags | `ASLR`, `info leak`, `serialização`, `Apple` |
| Link | https://projectzero.google/2025/09/pointer-leaks-through-pointer-keyed.html |

## Resumo

Técnica para vazar ponteiros remotamente sem memory corruption nem timing: a ordem de iteração de hash tables indexadas por ponteiro (NSDictionary etc.) revela bits de endereço após serialização.

## Tópicos para estudar

- [ ] hashDoS e ordem de hash tables
- [ ] Serialização como canal de leak
- [ ] Singletons (NSNull) e NSNumber

<details><summary>Seções do post original</summary>

- Introduction
- Background - the tech tree
- hashDoS
- hashDoS as a timing attack
- Linux: object ordering leak through in-order listing of a pointer-keyed tree
- Serialization attacks
- An artificial test case
- Building blocks
- The NSNull / CFNull singleton
- NSNumber
- NSDictionary
- The attack
- The basic idea: Infoleak through key ordering in serialized NSDictionary
- Extending it: Leaking the entire bucket index
- Some math: Leaking the entire hash_code
- Putting it together
- The reproducer
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Wrote in Phrack issue 53 back in 1998](https://phrack.org/issues/53/13)
- [Woot15 paper peles](https://www.usenix.org/system/files/conference/woot15/woot15-paper-peles.pdf)

**Talk / Slides / Vídeo**

- [2007 28C3 Effective DoS on web application platforms](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf)
- [28c3 4680 en effective dos attacks against web application platforms](https://media.ccc.de/v/28c3-4680-en-effective_dos_attacks_against_web_application_platforms)
- [Siphashdos 29c3 slides](https://www.aumasson.jp/siphash/siphashdos_29c3_slides.pdf)

**Blog post / Write-up**

- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Java Deserialization Cheat Sheet](https://github.com/GrrrDog/Java-Deserialization-Cheat-Sheet)


## Posts do Project Zero citados neste post

- [185 — How a simple Linux kernel memory corruption bug can lead to complete system compromise](../2021/185-2021-10-how-simple-linux-kernel-memory.md)

---
[⬅ Voltar ao índice](../../README.md)
