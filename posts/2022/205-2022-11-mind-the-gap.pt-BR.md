# 205 · Mind the Gap

> **Mind the Gap (patch gap)**

🇺🇸 [Read in English](205-2022-11-mind-the-gap.md)

| | |
|---|---|
| **Data** | 2022-11-22 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~3 min (687 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Patch gap](../../TOPICS.pt-BR.md#techniques-patch-gap) |
| **Palavras-chave** | `arm-mali`, `supply-chain` |
| **CVEs** | [CVE-2021-39793](https://www.cve.org/CVERecord?id=CVE-2021-39793), [CVE-2022-22706](https://www.cve.org/CVERecord?id=CVE-2022-22706), [CVE-2022-33917](https://www.cve.org/CVERecord?id=CVE-2022-33917), [CVE-2022-36449](https://www.cve.org/CVERecord?id=CVE-2022-36449) |
| **Post original** | https://projectzero.google/2022/11/mind-the-gap.html |

## Resumo

Bugs de GPU (ARM Mali) corrigidos upstream mas não aplicados em dispositivos, mostrando o patch gap também para vendors.

## Checklist de estudo

- [ ] Patch gap
- [ ] Cadeia de suprimentos Android

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟢 179 Política e Disclosure: edição 2021](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.pt-BR.md "Política e Disclosure: edição 2021")
- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")
- [🟢 200 0-days ITW de 2022... até agora](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora")

<details><summary>Seções do post original</summary>

- Introduction
- Taking a closer look
- The "Patch gap" is for vendors, too
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [FirstCon22](https://www.first.org/conference/2022/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/204-2022-11-a-very-powerful-clipboard-samsung-in-the-wild-exploit-chain.pt-BR.md) · [Próximo post →](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.pt-BR.md)
