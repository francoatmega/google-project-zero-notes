# 074 · Bypassing VirtualBox Process Hardening on Windows

> **Bypass do hardening de processos do VirtualBox no Windows**

🇺🇸 [Read in English](074-2017-08-bypassing-virtualbox-process-hardening.md)

| | |
|---|---|
| **Data** | 2017-08-23 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~26 min (5926 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `virtualbox`, `process-hardening`, `dll-loading`, `code-integrity` |
| **CVEs** | [CVE-2017-10129](https://www.cve.org/CVERecord?id=CVE-2017-10129), [CVE-2017-10204](https://www.cve.org/CVERecord?id=CVE-2017-10204), [CVE-2017-3563](https://www.cve.org/CVERecord?id=CVE-2017-3563) |
| **Série** | [Process hardening do VirtualBox](../../README.pt-BR.md#series-virtualbox-hardening) — parte 1 de 2 · [próxima parte](../../posts/2026/259-2026-11-virtualbox-process-hardening.pt-BR.md) → |
| **Post original** | https://projectzero.google/2017/08/bypassing-virtualbox-process-hardening.html |

## Resumo

Forshaw quebra o "process hardening" do VirtualBox explorando cadeia de confiança no registro COM, carregamento de DLLs em user-mode e carregamento de imagens no kernel.

## Checklist de estudo

- [ ] Proteção de processo contra admin/usuário
- [ ] COM registration hijacking
- [ ] DLL loading behavior
- [ ] Code integrity e image loading

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>

## Leia antes

- [🟡 043 Between a Rock and a Hard Link](../../posts/2015/043-2015-12-between-rock-and-hard-link.pt-BR.md "Between a Rock and a Hard Link")
- [🔴 070 Explorando .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.pt-BR.md "Explorando .NET Managed DCOM")

## Leia depois (posts posteriores que citam este)

- [🔴 092 Injetando código em Protected Processes via COM - Parte 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.pt-BR.md "Injetando código em Protected Processes via COM - Parte 1")
- [🔴 259 VirtualBox process hardening 2026: bypass com .NET e um único bit (WDAC/PPL)](../../posts/2026/259-2026-11-virtualbox-process-hardening.pt-BR.md "VirtualBox process hardening 2026: bypass com .NET e um único bit (WDAC/PPL)")

<details><summary>Seções do post original</summary>

- Oracle VirtualBox Process Hardening
- Exploiting the Chain-of-Trust in COM Registration
- Exploiting User-Mode DLL Loading Behavior
- Exploiting Kernel-Mode Image Loading Behavior
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Larimer VB2011](https://www.virusbulletin.com/uploads/pdf/conference_slides/2011/Larimer-VB2011.pdf)

**Blog post / write-up**

- [AppLocker bypass](http://subt0x10.blogspot.co.uk/2017/04/bypass-application-whitelisting-script.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.pt-BR.md) · [Próximo post →](../../posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.pt-BR.md)
