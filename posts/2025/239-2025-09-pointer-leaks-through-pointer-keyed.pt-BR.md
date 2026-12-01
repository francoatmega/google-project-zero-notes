# 239 · Pointer leaks through pointer-keyed data structures

> **Vazamento de ponteiros via estruturas indexadas por ponteiro**

🇺🇸 [Read in English](239-2025-09-pointer-leaks-through-pointer-keyed.md)

| | |
|---|---|
| **Data** | 2025-09-26 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~15 min (3430 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios), [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass) |
| **Palavras-chave** | `hash-tables`, `nsdictionary`, `serialisation`, `hashdos`, `pointer-leak` |
| **Post original** | https://projectzero.google/2025/09/pointer-leaks-through-pointer-keyed.html |

## Resumo

Técnica para vazar ponteiros remotamente sem memory corruption nem timing: a ordem de iteração de hash tables indexadas por ponteiro (NSDictionary etc.) revela bits de endereço após serialização.

## Checklist de estudo

- [ ] hashDoS e ordem de hash tables
- [ ] Serialização como canal de leak
- [ ] Singletons (NSNull) e NSNumber

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwnable.tw](https://pwnable.tw/) — Wargame permanente mais difícil, focado em exploração de heap e glibc moderna. <sub>CTF / wargame · avançado</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")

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

## Referências externas citadas

**Paper / PDF**

- [Wrote in Phrack issue 53 back in 1998](https://phrack.org/issues/53/13)
- [Woot15 paper peles](https://www.usenix.org/system/files/conference/woot15/woot15-paper-peles.pdf)

**Talk / slides / vídeo**

- [2007 28C3 Effective DoS on web application platforms](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf)
- [28c3 4680 en effective dos attacks against web application platforms](https://media.ccc.de/v/28c3-4680-en-effective_dos_attacks_against_web_application_platforms)
- [Siphashdos 29c3 slides](https://www.aumasson.jp/siphash/siphashdos_29c3_slides.pdf)

**Blog post / write-up**

- [Firefox cve 2016 9904 and cve 2017 5378 bugreport](https://thejh.net/misc/firefox-cve-2016-9904-and-cve-2017-5378-bugreport)
- [Java Deserialization Cheat Sheet](https://github.com/GrrrDog/Java-Deserialization-Cheat-Sheet)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/238-2025-08-from-chrome-renderer-code-exec-to-kernel.pt-BR.md) · [Próximo post →](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.pt-BR.md)
