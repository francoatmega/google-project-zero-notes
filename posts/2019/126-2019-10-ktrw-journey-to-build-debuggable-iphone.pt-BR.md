# 126 · KTRW: The journey to build a debuggable iPhone

> **KTRW: construindo um iPhone depurável**

🇺🇸 [Read in English](126-2019-10-ktrw-journey-to-build-debuggable-iphone.md)

| | |
|---|---|
| **Data** | 2019-10-28 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~31 min (7040 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `ktrw`, `ktrr`, `coresight`, `kernel-debugging`, `gdb-stub` |
| **Post original** | https://projectzero.google/2019/10/ktrw-journey-to-build-debuggable-iphone.html |

## Resumo

Brandon Azad cria um debugger de kernel para iPhones de produção usando registradores de debug do hardware e um bypass de KTRR, para pesquisadores sem dispositivos dev-fused.

## Checklist de estudo

- [ ] KTRR e mitigações de hardware
- [ ] Registradores de debug do ARM / CoreSight
- [ ] iBoot
- [ ] Debugger de kernel GDB stub

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/ktrw](https://github.com/googleprojectzero/ktrw) — Debugger de kernel iOS para iPhones de produção (arquivado).

## Leia antes

- [🟢 116 Mergulho profundo em cadeias de exploits iOS ITW (intro)](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.pt-BR.md "Mergulho profundo em cadeias de exploits iOS ITW (intro)")
- [🟡 117 Implant Teardown (implante iOS ITW)](../../posts/2019/117-2019-08-implant-teardown.pt-BR.md "Implant Teardown (implante iOS ITW)")

## Leia depois (posts posteriores que citam este)

- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")
- [🔴 150 One Byte to rule them all (iOS)](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md "One Byte to rule them all (iOS)")
- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")

<details><summary>Seções do post original</summary>

- The bootstrapping problem
- KTRR and other hardware mitigations
- The goals for a research iPhone
- iOS 10.1.1: The Yalu KTRR bypass
- iOS 11.1.2: Build your own iOS kernel debugger
- Researching iBoot
- All paths lead to debug registers
- Digging deeper
- Finding the registers
- Testing the debug registers
- More debugging features needed
- Bypassing KTRR
- KTRW
- Is this a security vulnerability?
- On research phones and SecureROM exploits
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [ARMv8 Architecture Reference Manual](https://static.docs.arm.com/ddi0487/ea/DDI0487E_a_armv8_arm.pdf?_ga=2.217107798.15093376.1567105706-274993115.1567105706)
- [Nailgun sp19](http://www.cs.wayne.edu/fengwei/paper/nailgun-sp19.pdf)
- [CoreSight Architecture Specification](https://static.docs.arm.com/ihi0029/e/coresight_v3_0_architecture_specification_IHI0029E.pdf)
- [DDI0480B coresight soc r1p0 trm](http://infocenter.arm.com/help/topic/com.arm.doc.ddi0480b/DDI0480B_coresight_soc_r1p0_trm.pdf)

**Blog post / write-up**

- [How to debug coresight basics part 1](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/how-to-debug-coresight-basics-part-1)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/125-2019-10-the-story-of-adobe-reader-symbols.pt-BR.md) · [Próximo post →](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.pt-BR.md)
