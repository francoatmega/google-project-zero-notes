# 114 · Down the Rabbit-Hole...

> **Down the Rabbit-Hole (CTF / ALPC do Windows)**

🇺🇸 [Read in English](114-2019-08-down-rabbit-hole.md)

| | |
|---|---|
| **Data** | 2019-08-13 |
| **Autor** | Tavis Ormandy |
| **Tempo de leitura** | ~20 min (4685 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `ctf`, `msctf`, `text-services-framework`, `alpc`, `ctftool` |
| **Post original** | https://projectzero.google/2019/08/down-rabbit-hole.html |

## Resumo

Tavis investiga o protocolo CTF (Text Services Framework) do Windows e descobre que é um protocolo sem autenticação que permite a qualquer processo atacar outros, incluindo sessões privilegiadas; lança ctftool.

## Checklist de estudo

- [ ] Text Services Framework / MSCTF
- [ ] ALPC e mensagens de janela
- [ ] Ausência de autenticação entre sessões
- [ ] Ferramenta ctftool

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- It all seemed so clear..
- Uh, string messages?

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Vídeo no YouTube](https://www.youtube.com/watch?v=r3vrzzDpmhc)
- [Vídeo no YouTube](https://www.youtube.com/watch?v=quenNNqoDBs)

**Blog post / write-up**

- [blogger.com/u/1/null](https://www.blogger.com/u/1/null)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md) · [Próximo post →](../../posts/2019/115-2019-08-the-many-possibilities-of-cve-2019-8646.pt-BR.md)
