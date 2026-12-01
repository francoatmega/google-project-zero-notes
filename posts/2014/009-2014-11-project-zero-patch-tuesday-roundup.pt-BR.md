# 009 · Project Zero Patch Tuesday roundup, November 2014

> **Patch Tuesday roundup - nov/2014**

🇺🇸 [Read in English](009-2014-11-project-zero-patch-tuesday-roundup.md)

| | |
|---|---|
| **Data** | 2014-11-19 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~3 min (749 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Navegador](../../TOPICS.pt-BR.md#components-browser), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `internet-explorer`, `epm`, `patch-tuesday` |
| **Post original** | https://projectzero.google/2014/11/project-zero-patch-tuesday-roundup.html |

## Resumo

Visão geral dos bugs do Project Zero corrigidos no Patch Tuesday de novembro de 2014: sandbox escapes do Internet Explorer (Forshaw), bugs de kernel e outros, com comentários sobre as classes de vulnerabilidade.

## Checklist de estudo

- [ ] Sandbox escapes do IE Enhanced Protected Mode
- [ ] Classes de bugs de EoP no Windows
- [ ] Como ler advisories e conectar com reports técnicos

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.pt-BR.md) · [Próximo post →](../../posts/2014/010-2014-11-pwn4fun-spring-2014-safari-part-ii.pt-BR.md)
