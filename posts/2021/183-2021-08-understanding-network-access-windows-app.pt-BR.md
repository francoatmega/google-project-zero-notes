# 183 · Understanding Network Access in Windows AppContainers

> **Acesso à rede em AppContainers Windows**

🇺🇸 [Read in English](183-2021-08-understanding-network-access-windows-app.md)

| | |
|---|---|
| **Data** | 2021-08-19 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~35 min (8076 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `wfp`, `windows-filtering-platform`, `appcontainer`, `firewall`, `capabilities` |
| **Post original** | https://projectzero.google/2021/08/understanding-network-access-windows-app.html |

## Resumo

Arquitetura do Windows Filtering Platform (layers, filters, callout drivers) e como capabilities restringem rede em AppContainers, com bugs encontrados.

## Checklist de estudo

- [ ] Windows Filtering Platform
- [ ] AppContainer capabilities
- [ ] Inspeção de configuração de firewall

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager e ferramentas para analisar sandboxes, tokens, RPC e COM no Windows.

<details><summary>Seções do post original</summary>

- Windows Firewall Architecture Primer
- Layers, Sublayers and Filters
- Filter Conditions
- Inspecting the Firewall Configuration
- Layer Configuration
- Filter Configuration
- Callout Drivers
- AppContainer Network Restrictions
- Client Capabilities
- Server Capabilities
- Localhost Access
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [Find wfp callouts](https://codemachine.com/articles/find_wfp_callouts.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/182-2021-06-an-epyc-escape-case-study-of-kvm.pt-BR.md) · [Próximo post →](../../posts/2021/184-2021-09-fuzzing-closed-source-javascript.pt-BR.md)
