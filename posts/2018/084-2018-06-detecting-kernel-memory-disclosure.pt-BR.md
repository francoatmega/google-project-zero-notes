# 084 · Detecting Kernel Memory Disclosure – Whitepaper

> **Detectando memory disclosure no kernel - whitepaper**

🇺🇸 [Read in English](084-2018-06-detecting-kernel-memory-disclosure.md)

| | |
|---|---|
| **Data** | 2018-06-21 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~1 min (288 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows), [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory), [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `bochspwn-reloaded`, `taint-tracking`, `whitepaper` |
| **Post original** | https://projectzero.google/2018/06/detecting-kernel-memory-disclosure.html |

## Resumo

Anúncio do whitepaper sobre Bochspwn Reloaded, instrumentação no Bochs que detecta vazamento de memória não inicializada do kernel; 70+ bugs no Windows e 10+ no Linux.

## Checklist de estudo

- [ ] Taint tracking de memória não inicializada
- [ ] Instrumentação dinâmica em emulador
- [ ] Kernel → user leaks

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [syzkaller](https://github.com/google/syzkaller) — Fuzzer de kernel coverage-guided do Google; o dashboard (syzbot) é uma fonte gratuita de bugs reais de kernel para analisar. <sub>ferramenta · avançado</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/bochspwn-reloaded](https://github.com/googleprojectzero/bochspwn-reloaded) — Instrumentação do Bochs que detecta vazamento de memória do kernel (arquivado).

## Leia depois (posts posteriores que citam este)

- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")

## Referências externas citadas

**Paper / PDF**

- [Detecting Kernel Memory Disclosure with x86 Emulation and Taint Tracking](http://j00ru.vexillium.org/papers/2018/bochspwn_reloaded.pdf)

**Talk / slides / vídeo**

- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)
- [Black Hat USA](http://j00ru.vexillium.org/slides/2017/bhusa.pdf)
- [INFILTRATE](http://j00ru.vexillium.org/slides/2018/infiltrate.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/083-2018-05-bypassing-mitigations-by-attacking-jit.pt-BR.md) · [Próximo post →](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.pt-BR.md)
