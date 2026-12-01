# 105 · Examining Pointer Authentication on the iPhone XS

> **Examinando Pointer Authentication no iPhone XS**

🇺🇸 [Read in English](105-2019-02-examining-pointer-authentication-on.md)

| | |
|---|---|
| **Data** | 2019-02-01 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~43 min (9905 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Bypass de PAC](../../TOPICS.pt-BR.md#techniques-pac-bypass), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `pac`, `armv8.3`, `a12`, `signing-gadgets`, `jop` |
| **Post original** | https://projectzero.google/2019/02/examining-pointer-authentication-on.html |

## Resumo

Análise da implementação de PAC da Apple no A12 e técnica para, com R/W de kernel, forjar assinaturas PAC das chaves A e executar código via JOP.

## Checklist de estudo

- [ ] ARMv8.3 Pointer Authentication
- [ ] Signing gadgets e fraquezas
- [ ] Onde as chaves PAC são configuradas
- [ ] Forjar PACs a partir de R/W de kernel

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 109 Splitting atoms in XNU](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.pt-BR.md "Splitting atoms in XNU")
- [🔴 121 Cadeia de exploits iOS ITW 4](../../posts/2019/121-2019-08-in-wild-ios-exploit-chain-4.pt-BR.md "Cadeia de exploits iOS ITW 4")
- [🟡 128 SockPuppet: exploit de kernel para iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md "SockPuppet: exploit de kernel para iOS 12.4")
- [🔴 133 iPhone remoto parte 3: da memory corruption ao JavaScript](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md "iPhone remoto parte 3: da memory corruption ao JavaScript")
- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")
- [🔴 150 One Byte to rule them all (iOS)](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md "One Byte to rule them all (iOS)")
- [🔴 158 JITSploitation III: subvertendo control flow](../../posts/2020/158-2020-09-jitsploitation-three.pt-BR.md "JITSploitation III: subvertendo control flow")
- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")
- [🔴 232 Blasting Past WebP (BLASTPASS)](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md "Blasting Past WebP (BLASTPASS)")

<details><summary>Seções do post original</summary>

- ARMv8.3-A Pointer Authentication
- A known limitation: signing gadgets
- Weaknesses against kernel attackers
- Reading PAC keys from kernel memory
- Cross-EL PAC forgeries
- Cross-key PAC forgeries
- Finding an entry point for kernel code execution
- Analyzing PAC on the A12
- Finding where PAC keys are set
- Observing runtime behavior
- Bypass attempts
- Implementation theories
- PAC EL-impersonation
- PAC-enable bits in SCTLR_EL1
- The (non-)existence of signing gadgets
- The fourth weakness
- A complete A-key forgery strategy for 16C50
- Stage 1: PACIZA-forgery
- Stage 2: PACIA/PACDA forgery
- Timeline
- Apple's fix
- Brute-force strategies
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)
- [ARM A64 Instruction Set Architecture](https://static.docs.arm.com/ddi0596/a/DDI_0596_ARM_a64_instruction_set_architecture.pdf)

**Talk / slides / vídeo**

- [Mark Rutland's slides](https://events.static.linuxfound.org/sites/events/files/slides/slides_23.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.pt-BR.md) · [Próximo post →](../../posts/2019/106-2019-02-the-curious-case-of-convexity-confusion.pt-BR.md)
