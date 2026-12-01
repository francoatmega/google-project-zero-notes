# 259 · VirtualBox Process Hardening on Windows 2026 Edition: What's a Single Bit Between Friends?

> **VirtualBox process hardening 2026: bypass com .NET e um único bit (WDAC/PPL)**

🇺🇸 [Read in English](259-2026-11-virtualbox-process-hardening.md)

| | |
|---|---|
| **Data** | 2026-11-23 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~13 min (3073 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass), [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse) |
| **Palavras-chave** | `virtualbox`, `process-hardening`, `dotnet`, `wdac`, `umci`, `ppl`, `wldp`, `anycpu` |
| **CVEs** | [CVE-2026-108398](https://www.cve.org/CVERecord?id=CVE-2026-108398), [CVE-2026-87268](https://www.cve.org/CVERecord?id=CVE-2026-87268) |
| **Série** | [Process hardening do VirtualBox](../../README.pt-BR.md#series-virtualbox-hardening) — parte 2 de 2 · ← [parte anterior](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md) |
| **Post original** | https://projectzero.google/2026/11/virtualbox-process-hardening.html |

## Resumo

Forshaw revisita o process hardening do VirtualBox no Windows: um assembly .NET compilado como AnyCPU faz o hook de NtCreateSection retornar STATUS_INVALID_IMAGE_FORMAT, e o .NET passa a carregar o arquivo sem as checagens de imagem. Limpar um único bit do cabeçalho PE estende o truque para contornar WDAC/UMCI no Windows 11 S Mode e injetar código em processos PPL.

## Checklist de estudo

- [ ] Carregamento de assemblies .NET (FlatImageLayout, Assembly::Load)
- [ ] Hooks de DLL loading do VirtualBox (NtCreateSection)
- [ ] COM hijacking para carregar assembly .NET
- [ ] WDAC, UMCI e a checagem WLDP
- [ ] Protected Process Light vs. Protected Process
- [ ] Critérios de servicing do MSRC e disclosure

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🔴 074 Bypass do hardening de processos do VirtualBox no Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md "Bypass do hardening de processos do VirtualBox no Windows")

<details><summary>Seções do post original</summary>

- .NET Assembly Loading
- VirtualBox DLL Loading Hooks
- Attacking WDAC and Protected Processes
- Reporting to Microsoft
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [DotNetToJScript](https://github.com/tyranid/dotnettojscript)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/258-2026-11-disclosure-policy.pt-BR.md)
