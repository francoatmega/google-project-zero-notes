# 140 · You Won't Believe what this One Line Change Did to the Chrome Sandbox

> **Uma mudança de uma linha que quebrou o sandbox do Chrome**

🇺🇸 [Read in English](140-2020-04-you-wont-believe-what-this-one-line.md)

| | |
|---|---|
| **Data** | 2020-04-21 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~20 min (4580 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `restricted-tokens`, `chrome-gpu-sandbox` |
| **CVEs** | [CVE-2020-0981](https://www.cve.org/CVERecord?id=CVE-2020-0981) |
| **Post original** | https://projectzero.google/2020/04/you-wont-believe-what-this-one-line.html |

## Resumo

Uma mudança no kernel do Windows sobre restricted tokens permitiu escapar do sandbox GPU do Chrome.

## Checklist de estudo

- [ ] Restricted tokens
- [ ] Sandbox do Chromium no Windows
- [ ] Dependência do SO

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 020 In-Console-Able - escapando de job objects no Windows](../../posts/2015/020-2015-05-in-console-able.pt-BR.md "In-Console-Able - escapando de job objects no Windows")
- [🟡 048 Explorando um thread handle vazado (MS16-032)](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.pt-BR.md "Explorando um thread handle vazado (MS16-032)")
- [🟡 129 Chamando servidores RPC locais do Windows via .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md "Chamando servidores RPC locais do Windows via .NET")

## Leia depois (posts posteriores que citam este)

- [🟡 143 Escape do sandbox do Firefox (CVE-2020-12388)](../../posts/2020/143-2020-06-ff-sandbox-escape-cve-2020-12388.pt-BR.md "Escape do sandbox do Firefox (CVE-2020-12388)")

<details><summary>Seções do post original</summary>

- Posted by James Forshaw, Project Zero
- Background to the Issue
- Escaping the Sandbox
- Wrapping Up

</details>

## Referências externas citadas

**Blog post / write-up**

- [Windows code injection bypassing cig](https://www.tiraniddo.dev/2019/08/windows-code-injection-bypassing-cig.html)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/139-2020-04-tfw-you-get-really-excited-you-patch.pt-BR.md) · [Próximo post →](../../posts/2020/141-2020-04-fuzzing-imageio.pt-BR.md)
