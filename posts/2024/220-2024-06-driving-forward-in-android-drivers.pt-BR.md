# 220 · Driving forward in Android drivers

> **Avançando em drivers Android**

🇺🇸 [Read in English](220-2024-06-driving-forward-in-android-drivers.md)

| | |
|---|---|
| **Data** | 2024-06-13 |
| **Autor** | Seth Jenkins |
| **Tempo de leitura** | ~22 min (5130 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `mediatek`, `drivers`, `selinux`, `jpeg-accelerator`, `ged` |
| **CVEs** | [CVE-2023-32832](https://www.cve.org/CVERecord?id=CVE-2023-32832), [CVE-2023-32837](https://www.cve.org/CVERecord?id=CVE-2023-32837) |
| **Post original** | https://projectzero.google/2024/06/driving-forward-in-android-drivers.html |

## Resumo

Seth Jenkins enumera drivers acessíveis por apps em dispositivos Android (MediaTek), encontra bugs (JPEG accelerator, GED) e mostra técnicas de exploração até root.

## Checklist de estudo

- [ ] Enumerar drivers acessíveis (SELinux)
- [ ] Bugs em drivers de vendor
- [ ] R/W arbitrário e root

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 215 Analisando um exploit Android ITW moderno](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.pt-BR.md "Analisando um exploit Android ITW moderno")

## Leia depois (posts posteriores que citam este)

- [🔴 228 Driver DSP da Qualcomm: escavando um exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.pt-BR.md "Driver DSP da Qualcomm: escavando um exploit")
- [🔴 246 Cadeia 0-click no Pixel 9, parte 2: BigWave](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md "Cadeia 0-click no Pixel 9, parte 2: BigWave")
- [🟢 247 Cadeia 0-click no Pixel 9, parte 3: e agora?](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md "Cadeia 0-click no Pixel 9, parte 3: e agora?")

<details><summary>Seções do post original</summary>

- Introduction
- Driver Enumeration: Not as Easy as it Looks
- MediaTek JPEG Decoding Accelerator
- The Journey to root
- Some Other Novel Exploitation Technique
- The GED driver
- Achieving arbitrary read
- Achieving arbitrary write
- Getting a root shell
- Conclusion
- Resources

</details>

## Referências externas citadas

**Paper / PDF**

- [Year in Review of ZeroDays](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Year_in_Review_of_ZeroDays.pdf)

**Talk / slides / vídeo**

- [Shmoocon2024 SethJenkins Driving Forward in Android Drivers.mp4](https://archive.org/details/shmoocon2024/Shmoocon2024-SethJenkins-Driving_Forward_in_Android_Drivers.mp4)

**Blog post / write-up**

- [C compilers often throw away writes to objects that are about to be freed](https://www.cryptologie.net/article/419/zeroing-memory-compiler-optimizations-and-memset_s/)

**RCA / material do Project Zero**

- [CVE 2022 22265](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-22265.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md) · [Próximo post →](../../posts/2024/221-2024-06-project-naptime.pt-BR.md)
