# 230 · Windows Bug Class: Accessing Trapped COM Objects with IDispatch

> **Classe de bug: objetos COM presos via IDispatch**

🇺🇸 [Read in English](230-2025-01-windows-bug-class-accessing-trapped-com.md)

| | |
|---|---|
| **Data** | 2025-01-30 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~18 min (4150 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `idispatch`, `type-libraries`, `ppl`, `trapped-com-objects`, `bug-class` |
| **CVEs** | [CVE-2014-0257](https://www.cve.org/CVERecord?id=CVE-2014-0257), [CVE-2017-0211](https://www.cve.org/CVERecord?id=CVE-2017-0211), [CVE-2019-0555](https://www.cve.org/CVERecord?id=CVE-2019-0555) |
| **Post original** | https://projectzero.google/2025/01/windows-bug-class-accessing-trapped-com.html |

## Resumo

Objetos COM acessíveis via IDispatch/type libraries podem expor objetos "presos" do lado do servidor, permitindo injeção em processos protegidos.

## Checklist de estudo

- [ ] IDispatch e type info
- [ ] Remoting e boundaries
- [ ] Protected Process injection

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🔴 070 Explorando .NET Managed DCOM](../../posts/2017/070-2017-04-exploiting-net-managed-dcom.pt-BR.md "Explorando .NET Managed DCOM")
- [🔴 092 Injetando código em Protected Processes via COM - Parte 1](../../posts/2018/092-2018-10-injecting-code-into-windows-protected.pt-BR.md "Injetando código em Protected Processes via COM - Parte 1")

<details><summary>Seções do post original</summary>

- Where Does IDispatch Fits In?
- Protected Process Injection
- The Problem with Windows 11
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [Others](https://blog.slowerzs.net/posts/pplsystem/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md) · [Próximo post →](../../posts/2025/231-2025-01-windows-exploitation-tricks-trapping.pt-BR.md)
