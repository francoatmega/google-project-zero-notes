# 090 · A cache invalidation bug in Linux memory management

> **Bug de invalidação de cache na gerência de memória do Linux**

🇺🇸 [Read in English](090-2018-09-a-cache-invalidation-bug-in-linux.md)

| | |
|---|---|
| **Data** | 2018-09-26 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~18 min (4028 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass) |
| **Palavras-chave** | `vmacache`, `vma`, `mm`, `dmesg`, `jop` |
| **CVEs** | [CVE-2018-17182](https://www.cve.org/CVERecord?id=CVE-2018-17182) |
| **Post original** | https://projectzero.google/2018/09/a-cache-invalidation-bug-in-linux.html |

## Resumo

Exploração do CVE-2018-17182 (vmacache sequence number overflow) causando UAF em VMAs, com leak via dmesg e JOP.

## Checklist de estudo

- [ ] vmacache e sequence numbers
- [ ] UAF de VMA
- [ ] Leaks via dmesg/WARN
- [ ] JOP no kernel

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) — Série clássica que resolve um desafio de kernel adicionando uma mitigação por vez (SMEP, SMAP, KPTI, KASLR). <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")

<details><summary>Seções do post original</summary>

- The bug
- Reachability and Impact
- BUG_ON(), WARN_ON_ONCE(), and dmesg
- The exploit: Incrementing the sequence number
- The exploit: Replacing the VMA
- The exploit: Leaking pointers from dmesg
- The exploit: JOP (the boring part)
- Fix timeline
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [CVE 2018 17182](https://people.canonical.com/~ubuntu-security/cve/2018/CVE-2018-17182.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/089-2018-09-oatmeal-on-universal-cereal-bus.pt-BR.md) · [Próximo post →](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.pt-BR.md)
