# Windows Sandbox Attack Surface Analysis

> **Análise de superfície de ataque de sandboxes Windows**

| Campo | Valor |
|---|---|
| Nº | 042 |
| Data | 2015-11-18 |
| Autor | James Forshaw |
| Tamanho | ~1691 palavras (~7 min de leitura) |
| Tags | `Windows`, `sandbox`, `tools` |
| Link | https://projectzero.google/2015/11/windows-sandbox-attack-surface-analysis.html |

## Resumo

Forshaw lança suas ferramentas (sandbox-attacksurface-analysis-tools) para enumerar o que um processo sandboxed pode acessar: arquivos, registro, objetos, handles, tokens e mitigações.

## Tópicos para estudar

- [ ] Enumeração de attack surface (Check* tools)
- [ ] TokenViewer, GetHandles, DumpProcessMitigations
- [ ] Automatizar detecção de regressões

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [presentation (YouTube)](https://www.youtube.com/watch?v=TN7429iGMU8)

**Blog post / Write-up**

- [Sandbox attacksurface analysis tools](https://github.com/google/sandbox-attacksurface-analysis-tools)


## Posts do Project Zero citados neste post

- [008 — Did the “Man With No Name” Feel Insecure?](../2014/008-2014-10-did-man-with-no-name-feel-insecure.md)

---
[⬅ Voltar ao índice](../../README.md)
