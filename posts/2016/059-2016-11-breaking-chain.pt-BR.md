# 059 · Breaking the Chain

> **Breaking the Chain - mitigando Win32k no Chrome**

🇺🇸 [Read in English](059-2016-11-breaking-chain.md)

| | |
|---|---|
| **Data** | 2016-11-29 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~12 min (2756 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Navegador](../../TOPICS.pt-BR.md#components-browser), [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Técnicas** | [Redução de superfície de ataque](../../TOPICS.pt-BR.md#techniques-attack-surface-reduction) |
| **Palavras-chave** | `win32k-lockdown`, `chrome`, `flash`, `ppapi` |
| **Post original** | https://projectzero.google/2016/11/breaking-chain.html |

## Resumo

Forshaw descreve o trabalho para desabilitar chamadas Win32k em processos do Chrome (incluindo Flash/PPAPI), reduzindo superfície de ataque do kernel acessível do sandbox.

## Checklist de estudo

- [ ] Win32k lockdown (System Call Disable Policy)
- [ ] Superfície do kernel a partir do renderer
- [ ] Desafios com Flash e DRM

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 027 Mitigações de exploit no Flash 18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.pt-BR.md "Mitigações de exploit no Flash 18.0.0.209")
- [🟡 035 Mitigações de symbolic links no Windows 10](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10")

## Leia depois (posts posteriores que citam este)

- [🔴 138 Escapando do sandbox do Chrome com RIDL](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.pt-BR.md "Escapando do sandbox do Chrome com RIDL")

<details><summary>Seções do post original</summary>

- The Problem with Win32k
- The Problems with Flash in Chrome
- Analysing the Problem
- Doomed Rights Management
- Avoiding #yolosec
- Wrap Up
- Thanks

</details>

## Referências externas citadas

**Blog post / write-up**

- [Disclosing vulnerabilities to protect](https://security.googleblog.com/2016/10/disclosing-vulnerabilities-to-protect.html)
- [Trustworthy Computing Memo](https://www.wired.com/2002/01/bill-gates-trustworthy-computing/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/058-2016-10-taskt-considered-harmful.pt-BR.md) · [Próximo post →](../../posts/2016/060-2016-12-bitunmap-attacking-android-ashmem.pt-BR.md)
