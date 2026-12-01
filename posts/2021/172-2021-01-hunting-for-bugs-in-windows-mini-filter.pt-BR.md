# 172 · Hunting for Bugs in Windows Mini-Filter Drivers

> **Caçando bugs em mini-filter drivers do Windows**

🇺🇸 [Read in English](172-2021-01-hunting-for-bugs-in-windows-mini-filter.md)

| | |
|---|---|
| **Data** | 2021-01-14 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~37 min (8474 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `filter-manager`, `mini-filters`, `altitudes`, `io-callbacks` |
| **CVEs** | [CVE-2018-0877](https://www.cve.org/CVERecord?id=CVE-2018-0877), [CVE-2019-0836](https://www.cve.org/CVERecord?id=CVE-2019-0836), [CVE-2020-17103](https://www.cve.org/CVERecord?id=CVE-2020-17103), [CVE-2020-17134](https://www.cve.org/CVERecord?id=CVE-2020-17134), [CVE-2020-17136](https://www.cve.org/CVERecord?id=CVE-2020-17136), [CVE-2020-17139](https://www.cve.org/CVERecord?id=CVE-2020-17139) |
| **Post original** | https://projectzero.google/2021/01/hunting-for-bugs-in-windows-mini-filter.html |

## Resumo

Guia de Forshaw sobre Filter Manager e mini-filters: registro, callbacks de IO, formas de tratar requisições e classes de bugs comuns, com exemplos.

## Checklist de estudo

- [ ] Filter Manager e altitudes
- [ ] Callbacks pre/post operation
- [ ] Classes de bugs em filtros de FS
- [ ] Ferramentas para enumerar filtros

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟡 073 Windows Exploitation Tricks: criação de diretório arbitrário → leitura de arquivo](../../posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.pt-BR.md "Windows Exploitation Tricks: criação de diretório arbitrário → leitura de arquivo")
- [🟡 108 Classe de bugs lógicos: Access Mode Mismatch no IO Manager](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.pt-BR.md "Classe de bugs lógicos: Access Mode Mismatch no IO Manager")

## Leia depois (posts posteriores que citam este)

- [🟡 174 Windows Exploitation Tricks: capturando acessos a memória virtual](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.pt-BR.md "Windows Exploitation Tricks: capturando acessos a memória virtual")

<details><summary>Seções do post original</summary>

- Filter Driver Implementation
- The Filter Manager and Mini-Filters
- Mini-Filter Registration
- Mini-Filter IO Request Operation Callbacks
- Handling IO Requests
- Pass the IO request unmodified
- Modify the IO request
- Modify the IO request response
- Complete the IO request with a success result
- Complete the IO request with an error result.
- Pass the IO request to a different file or device stack
- Mini-Filter Communication
- Device Object
- Filter Communication Ports
- Filter Callbacks
- Reparse Points
- Security Bug Classes
- Common and garden variety memory safety hazards
- Ignoring the RequestorMode Value
- Incorrect RequestorMode Check.
- Driver and Kernel IO Operation Mismatch
- Altitude sickness.
- Concurrency and Reentrancy
- Incorrect Forwarding of IO Operations
- Summary

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [video (YouTube)](https://www.youtube.com/watch?v=puNkbSTQtXY)
- [Reverse Engineering and Bug Hunting On KMDF Drivers](https://ioactive.com/wp-content/uploads/2018/09/Reverse_Engineering_and_Bug_Hunting_On_KMDF_Drivers.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/171-2021-01-introducing-in-wild-series.pt-BR.md) · [Próximo post →](../../posts/2021/173-2021-01-the-state-of-state-machines.pt-BR.md)
