# 008 · Did the “Man With No Name” Feel Insecure?

> **CVE-2014-3196 - objetos sem nome no Windows (Chrome)**

🇺🇸 [Read in English](008-2014-10-did-man-with-no-name-feel-insecure.md)

| | |
|---|---|
| **Data** | 2014-10-20 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~7 min (1611 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `chrome`, `object-manager`, `security-descriptors`, `shared-memory` |
| **CVEs** | [CVE-2014-3196](https://www.cve.org/CVERecord?id=CVE-2014-3196) |
| **Post original** | https://projectzero.google/2014/10/did-man-with-no-name-feel-insecure.html |

## Resumo

James Forshaw analisa um bug no Chrome para Windows ligado a seções de memória compartilhada sem nome e às permissões de objetos do kernel, revelando um detalhe pouco conhecido de segurança do Object Manager que permitia parte de uma cadeia de sandbox escape.

## Checklist de estudo

- [ ] Object Manager do Windows e objetos nomeados vs. sem nome
- [ ] Security descriptors e handles duplicados
- [ ] Sandbox do Chrome no Windows
- [ ] Primeira etapa de uma cadeia de sandbox escape

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🟢 042 Análise de superfície de ataque de sandboxes Windows](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.pt-BR.md "Análise de superfície de ataque de sandboxes Windows")

## Referências externas citadas

**Blog post / write-up**

- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/007-2014-10-more-mac-os-x-and-iphone-sandbox.pt-BR.md) · [Próximo post →](../../posts/2014/009-2014-11-project-zero-patch-tuesday-roundup.pt-BR.md)
