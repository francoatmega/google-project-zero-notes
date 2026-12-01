# 137 · Mitigations are attack surface, too

> **Mitigações também são superfície de ataque**

🇺🇸 [Read in English](137-2020-02-mitigations-are-attack-surface-too.md)

| | |
|---|---|
| **Data** | 2020-02-12 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~22 min (5014 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `samsung`, `proca`, `vendor-kernel`, `upstream-patch-gap` |
| **CVEs** | [CVE-2018-17972](https://www.cve.org/CVERecord?id=CVE-2018-17972) |
| **Post original** | https://projectzero.google/2020/02/mitigations-are-attack-surface-too.html |

## Resumo

Bug de memory corruption em módulo de segurança da Samsung (PROCA) no kernel do Galaxy A50, com exploit (instável) e um infoleak antigo corrigido upstream mas não no device.

## Checklist de estudo

- [ ] Modificações de vendor no kernel
- [ ] Race conditions e alargamento de janela
- [ ] Patches upstream não propagados

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 103 Problema de TLB em mremap() do Linux](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.pt-BR.md "Problema de TLB em mremap() do Linux")
- [🔴 127 Bad Binder: exploit Android ITW](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.pt-BR.md "Bad Binder: exploit Android ITW")

## Leia depois (posts posteriores que citam este)

- [🔴 151 The core of Apple is PPL](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md "The core of Apple is PPL")
- [🔴 156 Exploit MMS parte 5: derrotando ASLR e RCE](../../posts/2020/156-2020-08-mms-exploit-part-5-defeating-aslr-getting-rce.pt-BR.md "Exploit MMS parte 5: derrotando ASLR e RCE")
- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")

<details><summary>Seções do post original</summary>

- Vendor-specific kernel modifications
- Samsung's "Process Authenticator" (PROCA)
- The subsystem
- Two logic bugs
- A memory safety bug
- Becoming authenticated
- Basic race scenario
- Widening the race window
- An unfixed infoleak from September 2018
- Figuring out where preemption occurred
- Bypassing PAN using the direct mapping of a user page
- Spraying the heap
- Getting arbitrary read/write
- Doing something useful with the read/write
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [gave a talk about (YouTube)](https://youtube.com/watch?v=MIJL5wLUtKE)

**Blog post / write-up**

- [The hashDoS attack at 28C3](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/events/4680.en.html)
- [What stable kernel should i use](http://www.kroah.com/log/blog/2018/08/24/what-stable-kernel-should-i-use/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/136-2020-02-several-months-in-life-of-part2.pt-BR.md) · [Próximo post →](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.pt-BR.md)
