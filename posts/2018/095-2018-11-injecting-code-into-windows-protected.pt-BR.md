# 095 · Injecting Code into Windows Protected Processes using COM - Part 2

> **Injetando código em Protected Processes via COM - Parte 2**

🇺🇸 [Read in English](095-2018-11-injecting-code-into-windows-protected.md)

| | |
|---|---|
| **Data** | 2018-11-30 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~19 min (4279 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `protected-processes`, `com-remoting`, `docallback`, `werfaultsecure` |
| **Série** | [Injeção de código em Protected Processes do Windows](../../README.pt-BR.md#series-protected-processes-com) — parte 2 de 2 · ← [parte anterior](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.pt-BR.md) |
| **Post original** | https://projectzero.google/2018/11/injecting-code-into-windows-protected.html |

## Resumo

Estende a técnica para Protected Processes completos (PP-WindowsTCB) abusando de internals de COM remoting (DoCallback) e WerFaultSecure.

## Checklist de estudo

- [ ] COM remoting internals
- [ ] IRundown::DoCallback
- [ ] WerFaultSecure

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🔴 011 Sandbox escape do IE EPM (CVE-2014-6350)](../../posts/2014/011-2014-12-internet-explorer-epm-sandbox-escape.pt-BR.md "Sandbox escape do IE EPM (CVE-2014-6350)")
- [🟡 087 Windows Exploitation Tricks: criação de object directory arbitrário → EoP](../../posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.pt-BR.md "Windows Exploitation Tricks: criação de object directory arbitrário → EoP")
- [🔴 092 Injetando código em Protected Processes via COM - Parte 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.pt-BR.md "Injetando código em Protected Processes via COM - Parte 1")

<details><summary>Seções do post original</summary>

- Finding a New Target
- Digging into COM Remoting Internals
- Abusing DoCallback
- Using WerFaultSecure for its Original Purpose
- Putting it All Together
- Wrapping Up

</details>

## Referências externas citadas

**Paper / PDF**

- [NoSuchCon about PPL](http://www.nosuchcon.org/talks/2014/D3_05_Alex_ionescu_Breaking_protected_processes.pdf)

**Blog post / write-up**

- [Windows Defender System Guard](https://cloudblogs.microsoft.com/microsoftsecure/2018/04/19/introducing-windows-defender-system-guard-runtime-attestation/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/094-2018-10-heap-feng-shader-exploiting-swiftshader.pt-BR.md) · [Próximo post →](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md)
