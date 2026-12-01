# 160 · Attacking the Qualcomm Adreno GPU

> **Atacando a GPU Qualcomm Adreno**

🇺🇸 [Read in English](160-2020-09-attacking-qualcomm-adreno-gpu.md)

| | |
|---|---|
| **Data** | 2020-09-08 |
| **Autor** | Ben Hawkes |
| **Tempo de leitura** | ~28 min (6504 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `adreno`, `kgsl`, `qualcomm`, `gpu-shared-memory` |
| **CVEs** | [CVE-2019-10567](https://www.cve.org/CVERecord?id=CVE-2019-10567), [CVE-2020-11179](https://www.cve.org/CVERecord?id=CVE-2020-11179) |
| **Post original** | https://projectzero.google/2020/09/attacking-qualcomm-adreno-gpu.html |

## Resumo

Superfície do driver kgsl (Adreno) acessível de apps e bug que permite escapar do sandbox, com análise de mecanismos de GPU.

## Checklist de estudo

- [ ] Drivers de GPU no Android
- [ ] Memória compartilhada GPU/CPU
- [ ] Escape do sandbox de app

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")
- [🟢 196 The More You Know... 0-days ITW em 2021](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021")

## Referências externas citadas

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)
- [Armv8 a address translation 100940 0100 en](https://static.docs.arm.com/100940/0100/armv8_a_address%20translation_100940_0100_en.pdf)
- [SMMUv3 architecture specification IHI0070B](https://static.docs.arm.com/ihi0070/b/SMMUv3_architecture_specification_IHI0070B.pdf)

**Blog post / write-up**

- [CVE-2019-10567](https://www.qualcomm.com/company/product-security/bulletins/february-2020-bulletin#_cve-2019-10567)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md) · [Próximo post →](../../posts/2020/161-2020-10-announcing-fuzzilli-research-grant.pt-BR.md)
