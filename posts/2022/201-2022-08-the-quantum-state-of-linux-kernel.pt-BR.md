# 201 · The quantum state of Linux kernel garbage collection CVE-2021-0920 (Part I)

> **Garbage collection do kernel Linux - CVE-2021-0920 (Parte I)**

🇺🇸 [Read in English](201-2022-08-the-quantum-state-of-linux-kernel.md)

| | |
|---|---|
| **Data** | 2022-08-10 |
| **Autor** | Xingyu Jin |
| **Tempo de leitura** | ~21 min (4857 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux), [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `scm-rights`, `unix-sockets`, `garbage-collection`, `msg-peek` |
| **CVEs** | [CVE-2021-0920](https://www.cve.org/CVERecord?id=CVE-2021-0920), [CVE-2021-4083](https://www.cve.org/CVERecord?id=CVE-2021-4083) |
| **Série** | [GC do kernel Linux e race em SCM_RIGHTS (CVE-2021-0920)](../../README.pt-BR.md#series-linux-gc-scm-rights) — parte 2 de 2 · ← [parte anterior](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.pt-BR.md) |
| **Post original** | https://projectzero.google/2022/08/the-quantum-state-of-linux-kernel.html |

## Resumo

Análise do bug de race no garbage collector de sockets Unix (SCM_RIGHTS) explorado ITW em Android.

## Checklist de estudo

- [ ] SCM_RIGHTS e passagem de fds
- [ ] Inflight counting e GC
- [ ] MSG_PEEK race

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 192 Corrida contra o relógio: janelas de race minúsculas no kernel](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.pt-BR.md "Corrida contra o relógio: janelas de race minúsculas no kernel")

<details><summary>Seções do post original</summary>

- Overview of in-the-wild CVE-2021-0920 exploits
- Introduction
- What is SCM_RIGHTS?
- Sending
- Receiving
- Reference Counting and Inflight Counting
- Garbage Collection
- CVE-2021-0920 Root Cause Analysis
- recvmsg without MSG_PEEK flag
- recvmsg with MSG_PEEK flag
- recvmsg Examples
- UAF Scenario
- Patch Analysis
- CVE-2021-0920 was found in 2016
- Patch in 2021
- BUG_ON Added in 2017
- New Garbage Collection Discovered in 2021
- Part I Conclusion

</details>

## Referências externas citadas

**RCA / material do Project Zero**

- [CVE 2021 0920](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-0920.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md) · [Próximo post →](../../posts/2022/202-2022-10-rc4-is-still-considered-harmful.pt-BR.md)
