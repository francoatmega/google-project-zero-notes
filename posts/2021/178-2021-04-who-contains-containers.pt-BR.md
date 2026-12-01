# 178 · Who Contains the Containers?

> **Who Contains the Containers? (Windows containers)**

🇺🇸 [Read in English](178-2021-04-who-contains-containers.md)

| | |
|---|---|
| **Data** | 2021-04-01 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~21 min (4926 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de symbolic links](../../TOPICS.pt-BR.md#techniques-symlink-abuse), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `server-silos`, `windows-containers`, `container-escape` |
| **CVEs** | [CVE-2021-24096](https://www.cve.org/CVERecord?id=CVE-2021-24096), [CVE-2021-26864](https://www.cve.org/CVERecord?id=CVE-2021-26864), [CVE-2021-26865](https://www.cve.org/CVERecord?id=CVE-2021-26865), [CVE-2021-26891](https://www.cve.org/CVERecord?id=CVE-2021-26891) |
| **Post original** | https://projectzero.google/2021/04/who-contains-containers.html |

## Resumo

Forshaw pesquisa escapes de Windows Server Containers (silos) e encadeia bugs para fugir do contêiner, além do processo para corrigir.

## Checklist de estudo

- [ ] Server Silos e isolamento
- [ ] Engenharia reversa do kernel
- [ ] Container escape

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. <sub>ferramenta · intermediário</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")

<details><summary>Seções do post original</summary>

- Windows Containers Background
- Origins of the Research
- Research Process
- A Little Bit of Reverse Engineering
- Chaining the Exploits
- Getting the Issues Fixed
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [Windows Security Service Criteria](https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria)
- [What i learned from reverse engineering windows containers](https://unit42.paloaltonetworks.com/what-i-learned-from-reverse-engineering-windows-containers/)
- [Windows server containers vulnerabilities](https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/177-2021-03-in-wild-series-october-2020-0-day.pt-BR.md) · [Próximo post →](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.pt-BR.md)
