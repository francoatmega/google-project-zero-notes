# 250 · Bypassing Administrator Protection by Abusing UI Access

> **Bypass do Administrator Protection via UI Access**

🇺🇸 [Read in English](250-2026-02-windows-administrator-protection.md)

| | |
|---|---|
| **Data** | 2026-02-12 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~18 min (4111 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Abuso de tokens](../../TOPICS.pt-BR.md#techniques-token-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `administrator-protection`, `ui-access`, `uipi`, `secure-directories` |
| **Série** | [Windows Administrator Protection](../../README.pt-BR.md#series-administrator-protection) — parte 2 de 3 · ← [parte anterior](../../posts/2026/248-2026-01-windows-administrator-protection.pt-BR.md) · [próxima parte](../../posts/2026/251-2026-02-gphfh-deep-dive.pt-BR.md) → |
| **Post original** | https://projectzero.google/2026/02/windows-administrator-protection.html |

## Resumo

Causa raiz de 5 dos 9 bypasses do Administrator Protection: implementação de UI Access, diretórios seguros, perfis compartilhados e roubo de token.

## Checklist de estudo

- [ ] UI Access e UIPI
- [ ] Secure application directories
- [ ] Token stealing

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 248 Bypass do Windows Administrator Protection](../../posts/2026/248-2026-01-windows-administrator-protection.pt-BR.md "Bypass do Windows Administrator Protection")
- [🟡 129 Chamando servidores RPC locais do Windows via .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md "Chamando servidores RPC locais do Windows via .NET")

<details><summary>Seções do post original</summary>

- A Question of Accessibility
- Achieving Arbitrary UI Access Execution
- Bypassing the Secure Application Directory Check
- Repurposing an Existing Secure UI Access Executable
- Shared Profile and Environment
- Exploit RAiLaunchAdminProcess
- Access Token Stealing
- Silently Bypass Windows Administrator Protection
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Exploiting environment variables in](https://www.tiraniddo.dev/2017/05/exploiting-environment-variables-in.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/249-2026-01-sound-barrier-2.pt-BR.md) · [Próximo post →](../../posts/2026/251-2026-02-gphfh-deep-dive.pt-BR.md)
