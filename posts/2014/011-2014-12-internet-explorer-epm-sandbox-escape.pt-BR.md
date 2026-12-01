# 011 · Internet Explorer EPM Sandbox Escape CVE-2014-6350

> **Sandbox escape do IE EPM (CVE-2014-6350)**

🇺🇸 [Read in English](011-2014-12-internet-explorer-epm-sandbox-escape.md)

| | |
|---|---|
| **Data** | 2014-12-01 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~16 min (3737 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Navegador](../../TOPICS.pt-BR.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `internet-explorer`, `epm`, `com`, `marshaling`, `ftm` |
| **CVEs** | [CVE-2014-6350](https://www.cve.org/CVERecord?id=CVE-2014-6350) |
| **Post original** | https://projectzero.google/2014/12/internet-explorer-epm-sandbox-escape.html |

## Resumo

Forshaw explica um sandbox escape do Internet Explorer Enhanced Protected Mode que abusa de COM: marshaling de interfaces, free-threaded marshaler e construção de uma vtable falsa para obter execução de código no broker.

## Checklist de estudo

- [ ] Modelos de threading do COM, apartments e marshaling
- [ ] Free-Threaded Marshaler (FTM)
- [ ] Arquitetura broker/sandbox do IE
- [ ] Vazamento de segredo por processo e vtable falsa

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 095 Injetando código em Protected Processes via COM - Parte 2](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.pt-BR.md "Injetando código em Protected Processes via COM - Parte 2")

<details><summary>Seções do post original</summary>

- Posted by James Forshaw
- What Was the Vulnerability?
- Exploiting the Vulnerability
- COM Threading Models, Apartments and Interface Marshaling
- The Free-Threaded Marshaler
- Escaping the Sandbox
- Extract Per-Process Secret
- Constructing a Fake V-Table
- Marshaling an Object into Broker
- Wrapping it Up

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md) · [Próximo post →](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.pt-BR.md)
