# 042 · Windows Sandbox Attack Surface Analysis

> **Análise de superfície de ataque de sandboxes Windows**

🇺🇸 [Read in English](042-2015-11-windows-sandbox-attack-surface-analysis.md)

| | |
|---|---|
| **Data** | 2015-11-18 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~7 min (1691 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `sandbox-attacksurface-analysis-tools`, `tokenviewer`, `gethandles` |
| **Post original** | https://projectzero.google/2015/11/windows-sandbox-attack-surface-analysis.html |

## Resumo

Forshaw lança suas ferramentas (sandbox-attacksurface-analysis-tools) para enumerar o que um processo sandboxed pode acessar: arquivos, registro, objetos, handles, tokens e mitigações.

## Checklist de estudo

- [ ] Enumeração de attack surface (Check* tools)
- [ ] TokenViewer, GetHandles, DumpProcessMitigations
- [ ] Automatizar detecção de regressões

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — NtObjectManager e ferramentas para analisar sandboxes, tokens, RPC e COM no Windows.

## Leia antes

- [🟡 008 CVE-2014-3196 - objetos sem nome no Windows (Chrome)](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.pt-BR.md "CVE-2014-3196 - objetos sem nome no Windows (Chrome)")

<details><summary>Seções do post original</summary>

- Background
- The Check* Tools
- And the Best of the Rest
- DumpProcessMitigations
- EditSection
- GetHandles
- TokenViewer
- Wrapup

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [presentation (YouTube)](https://www.youtube.com/watch?v=TN7429iGMU8)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools](https://github.com/google/sandbox-attacksurface-analysis-tools)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/041-2015-11-hack-galaxy-hunting-bugs-in-samsung.pt-BR.md) · [Próximo post →](../../posts/2015/043-2015-12-between-rock-and-hard-link.pt-BR.md)
