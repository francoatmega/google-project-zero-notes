# 092 · Injecting Code into Windows Protected Processes using COM - Part 1

> **Injetando código em Protected Processes via COM - Parte 1**

🇺🇸 [Read in English](092-2018-10-injecting-code-into-windows-protected.md)

| | |
|---|---|
| **Data** | 2018-10-16 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~21 min (4881 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `ppl`, `protected-processes`, `ngen`, `knowndlls`, `code-integrity` |
| **CVEs** | [CVE-2018-8449](https://www.cve.org/CVERecord?id=CVE-2018-8449) |
| **Série** | [Injeção de código em Protected Processes do Windows](../../README.pt-BR.md#series-protected-processes-com) — parte 1 de 2 · [próxima parte](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.pt-BR.md) → |
| **Post original** | https://projectzero.google/2018/10/injecting-code-into-windows-protected.html |

## Resumo

Técnica que combina vários bugs para injetar código arbitrário em processo PPL-WindowsTCB, envolvendo NGEN e KnownDlls.

## Checklist de estudo

- [ ] Protected Processes / PPL
- [ ] Code Integrity e assinaturas
- [ ] KnownDlls e section objects
- [ ] NGEN como alvo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🔴 070 Explorando .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.pt-BR.md "Explorando .NET Managed DCOM")
- [🔴 074 Bypass do hardening de processos do VirtualBox no Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md "Bypass do hardening de processos do VirtualBox no Windows")
- [🟡 087 Windows Exploitation Tricks: criação de object directory arbitrário → EoP](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.pt-BR.md "Windows Exploitation Tricks: criação de object directory arbitrário → EoP")

## Leia depois (posts posteriores que citam este)

- [🔴 095 Injetando código em Protected Processes via COM - Parte 2](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.pt-BR.md "Injetando código em Protected Processes via COM - Parte 2")
- [🔴 230 Classe de bug: objetos COM presos via IDispatch](../../posts/2025/230-2025-01-windows-bug-class-accessing-trapped-com.pt-BR.md "Classe de bug: objetos COM presos via IDispatch")

<details><summary>Seções do post original</summary>

- Background on Windows Protected Processes
- Finding New Targets
- Injecting Arbitrary Code Into NGEN
- KnownDlls and Protected Processes.
- Elevating to PPL-Windows TCB
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Recon Montreal 2018](https://recon.cx/2018/montreal/)

**Blog post / write-up**

- [Windows Security Service Criteria](https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.pt-BR.md) · [Próximo post →](../../posts/2018/093-2018-10-deja-xnu.pt-BR.md)
