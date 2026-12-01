# 251 · A Deep Dive into the GetProcessHandleFromHwnd API

> **Mergulho na API GetProcessHandleFromHwnd**

🇺🇸 [Read in English](251-2026-02-gphfh-deep-dive.md)

| | |
|---|---|
| **Data** | 2026-02-26 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~13 min (3103 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `getprocesshandlefromhwnd`, `ui-access`, `protected-processes` |
| **CVEs** | [CVE-2023-41772](https://www.cve.org/CVERecord?id=CVE-2023-41772) |
| **Série** | [Windows Administrator Protection](../../README.pt-BR.md#series-administrator-protection) — parte 3 de 3 · ← [parte anterior](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md) |
| **Post original** | https://projectzero.google/2026/02/gphfh-deep-dive.html |

## Resumo

Histórico da API GetProcessHandleFromHwnd (várias versões) e como abusá-la para sequestrar processo protegido TCB.

## Checklist de estudo

- [ ] Window messages e handles de processo
- [ ] UI Access
- [ ] Protected Processes

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>

## Leia antes

- [🟡 250 Bypass do Administrator Protection via UI Access](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md "Bypass do Administrator Protection via UI Access")

<details><summary>Seções do post original</summary>

- The First Version
- The Second Version
- The Third Version
- The Latest Version
- Hijacking a TCB level Protected Process
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Blog post](https://googleprojectzero.blogspot.com/2018/11/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md) · [Próximo post →](../../posts/2026/252-2026-03-mutational-grammar-fuzzing.pt-BR.md)
