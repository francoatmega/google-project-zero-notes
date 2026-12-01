# 063 · Attacking the Windows NVIDIA Driver

> **Atacando o driver NVIDIA no Windows**

🇺🇸 [Read in English](063-2017-02-attacking-windows-nvidia-driver.md)

| | |
|---|---|
| **Data** | 2017-02-14 |
| **Autor** | Oliver Chang |
| **Tempo de leitura** | ~8 min (1796 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [GPU e gráficos](../../TOPICS.pt-BR.md#components-gpu) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `nvidia`, `wddm`, `dxgkddiescape`, `chrome-gpu-process` |
| **Post original** | https://projectzero.google/2017/02/attacking-windows-nvidia-driver.html |

## Resumo

Oliver Chang analisa a superfície do driver kernel NVIDIA (WDDM: DxgkDdiEscape etc.) e vários bugs encontrados, discutindo vetores a partir do processo GPU do Chrome.

## Checklist de estudo

- [ ] Interfaces WDDM (Escape, SubmitBuffer)
- [ ] Validação incorreta de entradas de usuário
- [ ] Superfície de drivers de GPU

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>

<details><summary>Seções do post original</summary>

- Kernel WDDM interfaces
- DxgkDdiEscape
- DxgkDdiSubmitBufferVirtual
- Others
- Exposed devices
- More interesting bugs
- NvStreamKms
- Incorrect validation in UVMLiteController
- Remote attack vector?
- NVIDIA’s response
- Timeline
- Patch gap
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [372.90 win10 win8 win7 desktop release notes](http://us.download.nvidia.com/Windows/372.90/372.90-win10-win8-win7-desktop-release-notes.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/062-2017-02-lifting-hyper-visor-bypassing-samsungs.pt-BR.md) · [Próximo post →](../../posts/2017/064-2017-03-project-zero-prize-conclusion.pt-BR.md)
