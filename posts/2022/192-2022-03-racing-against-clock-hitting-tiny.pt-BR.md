# 192 · Racing against the clock -- hitting a tiny kernel race window

> **Corrida contra o relógio: janelas de race minúsculas no kernel**

🇺🇸 [Read in English](192-2022-03-racing-against-clock-hitting-tiny.md)

| | |
|---|---|
| **Data** | 2022-03-24 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~28 min (6496 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `race-window`, `timers`, `cache-misses`, `scm-rights` |
| **CVEs** | [CVE-2021-0920](https://www.cve.org/CVERecord?id=CVE-2021-0920) |
| **Série** | [GC do kernel Linux e race em SCM_RIGHTS (CVE-2021-0920)](../../README.pt-BR.md#series-linux-gc-scm-rights) — parte 1 de 2 · [próxima parte](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.pt-BR.md) → |
| **Post original** | https://projectzero.google/2022/03/racing-against-clock-hitting-tiny.html |

## Resumo

Jann Horn alarga janela de race no kernel usando misses de cache, interrupções de timer e listas grandes para atingir confiabilidade, medindo resultados.

## Checklist de estudo

- [ ] Técnicas para widening de race windows
- [ ] Timers e interrupções
- [ ] Medição estatística

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) — Programa do Google de exploração do kernel Linux; os exploits enviados em google/security-research são ótimo material de estudo. <sub>CTF / wargame · avançado</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 201 Garbage collection do kernel Linux - CVE-2021-0920 (Parte I)](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.pt-BR.md "Garbage collection do kernel Linux - CVE-2021-0920 (Parte I)")

<details><summary>Seções do post original</summary>

- Introduction
- The bug
- The race
- Missing some cache
- An interruption
- Setting an alarm
- [Sidenote] Absolute timers: Not quite absolute
- A really big list of things to do
- Measuring race outcomes
- Results: Debian kernel, on Tiger Lake
- Results: Other kernel, on Skylake
- How important is the cache miss?
- But wait, those graphs make no sense!
- (No) surprise: clock speed matters
- Causing a UAF
- Conclusion(s)
- Appendix: How impatient are interrupts?

</details>

## Referências externas citadas

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)
- [Eviction set](https://www.cs.columbia.edu/~simha/spyjs.ccs15.pdf)
- [Intel SDM, Volume 3A](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-software-developer-vol-3a-part-1-manual.pdf#page=378)

**Blog post / write-up**

- [Anders Fogh's blogpost](https://dreamsofastone.blogspot.com/2016/02/row-hammer-java-script-and-mesi.html)
- [Gamozo Labs' Sushi Roll](https://gamozolabs.github.io/metrology/2019/08/19/sushi_roll.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/191-2022-02-a-walk-through-project-zero-metrics.pt-BR.md) · [Próximo post →](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md)
