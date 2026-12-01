# 129 · Calling Local Windows RPC Servers from .NET

> **Chamando servidores RPC locais do Windows via .NET**

🇺🇸 [Read in English](129-2019-12-calling-local-windows-rpc-servers-from.md)

| | |
|---|---|
| **Data** | 2019-12-17 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~16 min (3742 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `rpc`, `alpc`, `ndr`, `ntobjectmanager`, `powershell`, `uac-bypass` |
| **Post original** | https://projectzero.google/2019/12/calling-local-windows-rpc-servers-from.html |

## Resumo

Forshaw apresenta ferramentas (NtObjectManager) para gerar clientes RPC em .NET a partir de servidores locais, com exemplo de UAC bypass.

## Checklist de estudo

- [ ] ALPC/RPC local
- [ ] Parsing de interfaces NDR
- [ ] PowerShell para pesquisa
- [ ] UAC bypass

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager e ferramentas para analisar sandboxes, tokens, RPC e COM no Windows.

## Leia antes

- [🟡 111 Windows Exploitation Tricks: abusando do debugger user-mode](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.pt-BR.md "Windows Exploitation Tricks: abusando do debugger user-mode")

## Leia depois (posts posteriores que citam este)

- [🟡 140 Uma mudança de uma linha que quebrou o sandbox do Chrome](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.pt-BR.md "Uma mudança de uma linha que quebrou o sandbox do Chrome")
- [🟡 187 Windows Exploitation Tricks: relay de autenticação DCOM](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.pt-BR.md "Windows Exploitation Tricks: relay de autenticação DCOM")
- [🟢 227 Atualizações do OleView.NET](../../posts/2024/227-2024-12-windows-tooling-updates-oleviewnet.pt-BR.md "Atualizações do OleView.NET")
- [🟡 250 Bypass do Administrator Protection via UI Access](../../posts/2026/250-2026-02-windows-administrator-protection.pt-BR.md "Bypass do Administrator Protection via UI Access")

<details><summary>Seções do post original</summary>

- Background
- Has it Been Done Before?
- RPC View
- RPCForge
- SMBLibrary
- The Implementation
- Worked Example - UAC Bypass
- Overview
- Using PowerShell to Exploit
- Using RPC Clients from C#

</details>

## Referências externas citadas

**Paper / PDF**

- [Here](http://www.powerofcommunity.net/poc2019/James.pdf)
- [PacSec on Local RPC](https://pacsec.jp/psj17/PSJ2017_Rouault_Imbert_alpc_rpc_pacsec.pdf)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md) · [Próximo post →](../../posts/2020/130-2020-01-policy-and-disclosure-2020-edition.pt-BR.md)
