# 240 · Defeating KASLR by Doing Nothing at All

> **Derrotando KASLR sem fazer nada**

🇺🇸 [Read in English](240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md)

| | |
|---|---|
| **Data** | 2025-11-03 |
| **Autor** | Seth Jenkins |
| **Tempo de leitura** | ~8 min (1778 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android), [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass) |
| **Palavras-chave** | `linear-map`, `arm64`, `pixel`, `physical-kaslr` |
| **Post original** | https://projectzero.google/2025/11/defeating-kaslr-by-doing-nothing-at-all.html |

## Resumo

Em Pixels, o endereço físico do kernel não é randomizado e o linear map é previsível, permitindo calcular endereços virtuais estáticos sem leak.

## Checklist de estudo

- [ ] Linear mapping do Linux
- [ ] Randomização física vs. virtual
- [ ] Impacto em dispositivos ARM64

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) — Série clássica que resolve um desafio de kernel adicionando uma mitigação por vez (SMEP, SMAP, KPTI, KASLR). <sub>leitura · intermediário</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 206 Explorando CVE-2022-42703 - o retorno do stack attack](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.pt-BR.md "Explorando CVE-2022-42703 - o retorno do stack attack")

## Leia depois (posts posteriores que citam este)

- [🔴 246 Cadeia 0-click no Pixel 9, parte 2: BigWave](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md "Cadeia 0-click no Pixel 9, parte 2: BigWave")
- [🟢 247 Cadeia 0-click no Pixel 9, parte 3: e agora?](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md "Cadeia 0-click no Pixel 9, parte 3: e agora?")
- [🔴 253 Cadeia 0-click no Pixel 10](../../posts/2026/253-2026-05-pixel-10-exploit.pt-BR.md "Cadeia 0-click no Pixel 10")

<details><summary>Seções do post original</summary>

- Introduction
- The Linux Linear Mapping
- Kernel physical address non-randomization
- Calculating static kernel virtual addresses
- Impact on devices with kernel physical address randomization
- The Prognosis
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/239-2025-09-pointer-leaks-through-pointer-keyed.pt-BR.md) · [Próximo post →](../../posts/2025/241-2025-12-android-itw-dng.pt-BR.md)
