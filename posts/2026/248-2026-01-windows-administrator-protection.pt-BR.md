# 248 · Bypassing Windows Administrator Protection

> **Bypass do Windows Administrator Protection**

🇺🇸 [Read in English](248-2026-01-windows-administrator-protection.md)

| | |
|---|---|
| **Data** | 2026-01-26 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~20 min (4560 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `administrator-protection`, `uac`, `logon-sessions`, `dos-devices` |
| **Série** | [Windows Administrator Protection](../../README.pt-BR.md#series-administrator-protection) — parte 1 de 3 · [próxima parte](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md) → |
| **Post original** | https://projectzero.google/2026/26/windows-administrator-protection.html |

## Resumo

Visão do novo Administrator Protection do Windows 11 25H2 e um bypass via logon sessions e criação de diretório de objetos DOS device.

## Checklist de estudo

- [ ] Administrator Protection vs. UAC
- [ ] Logon sessions
- [ ] DOS device object directory

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>

<details><summary>Seções do post original</summary>

- The Problem Administration Protection is Trying to Solve
- Researching Administrator Protection
- Logon Sessions
- Creating a DOS Device Object Directory
- Bypassing Administrator Protection
- Final Thoughts

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [here’s a video (YouTube)](https://www.youtube.com/watch?v=H03b0UaogVs)

**Blog post / write-up**

- [Administrator Protection](https://blogs.windows.com/windowsdeveloper/2025/05/19/enhance-your-application-security-with-administrator-protection/)
- [Exploiting environment variables in](https://www.tiraniddo.dev/2017/05/exploiting-environment-variables-in.html)
- [Reading your way around uac part 1](https://www.tiraniddo.dev/2017/05/reading-your-way-around-uac-part-1.html)
- [Administrator protection on windows 11](https://techcommunity.microsoft.com/blog/windows-itpro-blog/administrator-protection-on-windows-11/4303482)
- [Bypassing uac in most complex way](https://www.tiraniddo.dev/2022/03/bypassing-uac-in-most-complex-way.html)
- [Sudo on windows quick rundown](https://www.tiraniddo.dev/2024/02/sudo-on-windows-quick-rundown.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md) · [Próximo post →](../../posts/2026/249-2026-01-sound-barrier-2.pt-BR.md)
