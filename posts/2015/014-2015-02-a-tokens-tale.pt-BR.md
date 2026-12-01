# 014 · A Token’s Tale

> **A Token's Tale - por que escrevemos PoCs**

🇺🇸 [Read in English](014-2015-02-a-tokens-tale.md)

| | |
|---|---|
| **Data** | 2015-02-09 |
| **Autor** | James Forshaw currently impersonating NT AUTHORITY |
| **Tempo de leitura** | ~15 min (3474 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de tokens](../../TOPICS.pt-BR.md#techniques-token-abuse), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `tokens`, `impersonation`, `reporting` |
| **CVEs** | [CVE-2015-0002](https://www.cve.org/CVERecord?id=CVE-2015-0002) |
| **Post original** | https://projectzero.google/2015/02/a-tokens-tale_9.html |

## Resumo

Forshaw mostra, a partir de um bug de impersonation em tokens do Windows, por que o Project Zero investe em provas de conceito completas: o processo de reportar, provar explorabilidade por experimentação e transformar um bug aparentemente trivial em EoP real.

## Checklist de estudo

- [ ] Tokens do Windows e níveis de impersonation
- [ ] Processo de report e escrita de PoC
- [ ] Experimentação para provar explorabilidade
- [ ] EoP para SYSTEM

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 010 pwn4fun 2014 Safari - Parte II (kernel/sandbox)](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md "pwn4fun 2014 Safari - Parte II (kernel/sandbox)")
- [🟡 012 Encontrando e explorando vulnerabilidades no ntpd](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.pt-BR.md "Encontrando e explorando vulnerabilidades no ntpd")
- [🔴 013 Explorando NVMAP para escapar do sandbox do Chrome (Android)](../../posts/2015/013-2015-01-exploiting-nvmap-to-escape-chrome.pt-BR.md "Explorando NVMAP para escapar do sandbox do Chrome (Android)")

<details><summary>Seções do post original</summary>

- Reporting a Vulnerability
- Writing up a Report
- Proving Exploitability through Experimentation
- Developing a Proof of Concept
- Vulnerability Technical Details
- Proving Trivial Exploitation
- Improving the Proof-of-Concept
- Final Bit of Fun
- Conclusions

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/013-2015-01-exploiting-nvmap-to-escape-chrome.pt-BR.md) · [Próximo post →](../../posts/2015/015-2015-02-exploitingscve-2015-0318sinsflash.pt-BR.md)
