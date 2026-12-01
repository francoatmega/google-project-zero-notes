# 045 · Raising the Dead

> **Raising the Dead - ressuscitando processos (Terminal Services)**

🇺🇸 [Read in English](045-2016-01-raising-dead.md)

| | |
|---|---|
| **Data** | 2016-01-12 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~17 min (3989 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `terminal-services`, `sessions` |
| **Post original** | https://projectzero.google/2016/01/raising-dead.html |

## Resumo

Bug em Terminal Services que permite "ressuscitar" processos de outros usuários; parece DoS mas Forshaw mostra que é EoP explorável em sistemas multiusuário.

## Checklist de estudo

- [ ] Sessões e Terminal Services
- [ ] Reuso de identificadores de processo/sessão
- [ ] De DoS aparente a EoP

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- Terminal Services Background
- The Vulnerability
- Voodoo Magic
- Exploiting for Elevation of Privilege

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.pt-BR.md) · [Próximo post →](../../posts/2016/046-2016-02-racing-midi-messages-in-chrome.pt-BR.md)
