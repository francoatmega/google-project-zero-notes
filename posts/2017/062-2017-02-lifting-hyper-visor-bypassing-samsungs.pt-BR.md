# 062 · Lifting the (Hyper) Visor: Bypassing Samsung’s Real-Time Kernel Protection

> **Lifting the (Hyper) Visor: bypass do RKP da Samsung**

🇺🇸 [Read in English](062-2017-02-lifting-hyper-visor-bypassing-samsungs.md)

| | |
|---|---|
| **Data** | 2017-02-08 |
| **Autor** | Gal Beniamini |
| **Tempo de leitura** | ~25 min (5658 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Hipervisor / VM](../../TOPICS.pt-BR.md#components-hypervisor), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `samsung`, `rkp`, `el2`, `stage-2`, `kernel-integrity` |
| **Post original** | https://projectzero.google/2017/02/lifting-hyper-visor-bypassing-samsungs.html |

## Resumo

Gal Beniamini analisa o Real-Time Kernel Protection da Samsung (hypervisor EL2) e mostra como contornar cada mitigação: KASLR, carregar código de kernel arbitrário, proteções de memória EL1 e acesso a memória stage 2.

## Checklist de estudo

- [ ] ARM exception levels (EL1/EL2) e hipervisores
- [ ] Kernel integrity monitoring
- [ ] Stage 2 translation
- [ ] Bypasses e melhorias de design

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 060 BitUnmap: atacando o ashmem do Android](../../posts/2016/060-2016-12-bitunmap-attacking-android-ashmem.pt-BR.md "BitUnmap: atacando o ashmem do Android")

## Leia depois (posts posteriores que citam este)

- [🔴 068 Over The Air: Broadcom Wi-Fi (Parte 2) - do chip ao kernel](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.pt-BR.md "Over The Air: Broadcom Wi-Fi (Parte 2) - do chip ao kernel")

<details><summary>Seções do post original</summary>

- HYP 101
- Mitigation #1 - KASLR
- Mitigation #2 - Loading Arbitrary Kernel Code
- Mitigation #3 - Bypassing EL1 Memory Controls
- Mitigation #4 - Accessing Stage 2 Unmapped Memory
- Design Improvements to RKP

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Us 16 Fogh Using Undocumented CPU Behaviour To See Into Kernel Mode And Break KASLR In The Process](https://www.blackhat.com/docs/us-16/materials/us-16-Fogh-Using-Undocumented-CPU-Behaviour-To-See-Into-Kernel-Mode-And-Break-KASLR-In-The-Process.pdf)
- [Us 16 Jang Breaking Kernel Address Space Layout Randomization KASLR With Intel TSX wp](https://www.blackhat.com/docs/us-16/materials/us-16-Jang-Breaking-Kernel-Address-Space-Layout-Randomization-KASLR-With-Intel-TSX-wp.pdf)

**Blog post / write-up**

- [RKP documentation](https://www2.samsungknox.com/en/blog/real-time-kernel-protection-rkp)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.pt-BR.md) · [Próximo post →](../../posts/2017/063-2017-02-attacking-windows-nvidia-driver.pt-BR.md)
