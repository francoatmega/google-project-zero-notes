# 246 · A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave

> **Cadeia 0-click no Pixel 9, parte 2: BigWave**

🇺🇸 [Read in English](246-2026-01-pixel-0-click-part-2.md)

| | |
|---|---|
| **Data** | 2026-01-14 |
| **Autor** | Seth Jenkins |
| **Tempo de leitura** | ~10 min (2399 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass), [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `pixel-9`, `bigwave`, `drivercartographer`, `mediacodec` |
| **Série** | [Cadeia 0-click para o Pixel 9/10](../../README.pt-BR.md#series-pixel-0-click) — parte 2 de 4 · ← [parte anterior](../../posts/2026/245-2026-01-pixel-0-click-part-1.pt-BR.md) · [próxima parte](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md) → |
| **Post original** | https://projectzero.google/2026/01/pixel-0-click-part-2.html |

## Resumo

A partir do contexto mediacodec, Seth Jenkins acha bug no driver /dev/bigwave, usa o truque de KASLR sem leak e obtém R/W de kernel para completar a cadeia.

## Checklist de estudo

- [ ] DriverCartographer e enumeração de drivers
- [ ] Bug no BigWave
- [ ] Integração das etapas

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 245 Cadeia 0-click no Pixel 9, parte 1: Dolby](../../posts/2026/245-2026-01-pixel-0-click-part-1.pt-BR.md "Cadeia 0-click no Pixel 9, parte 1: Dolby")
- [🔴 215 Analisando um exploit Android ITW moderno](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.pt-BR.md "Analisando um exploit Android ITW moderno")
- [🔴 220 Avançando em drivers Android](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.pt-BR.md "Avançando em drivers Android")
- [🔴 228 Driver DSP da Qualcomm: escavando um exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.pt-BR.md "Driver DSP da Qualcomm: escavando um exploit")
- [🟡 240 Derrotando KASLR sem fazer nada](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.pt-BR.md "Derrotando KASLR sem fazer nada")

<details><summary>Seções do post original</summary>

- The (Very Short) Bug Hunt
- The Nicest Bug
- Defeating KASLR (by doing nothing at all)
- Creating an arbitrary read/write
- Integrating into the Dolby exploit
- Finalizing the exploit

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/245-2026-01-pixel-0-click-part-1.pt-BR.md) · [Próximo post →](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md)
