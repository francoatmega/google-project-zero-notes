# 047 · The Definitive Guide on Win32 to NT Path Conversion

> **Guia definitivo de conversão de paths Win32 → NT**

🇺🇸 [Read in English](047-2016-02-the-definitive-guide-on-win32-to-nt.md)

| | |
|---|---|
| **Data** | 2016-02-29 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~21 min (4855 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `paths`, `dos-paths`, `nt-paths`, `unc`, `path-normalisation` |
| **Post original** | https://projectzero.google/2016/02/the-definitive-guide-on-win32-to-nt.html |

## Resumo

Forshaw cataloga todos os tipos de path DOS/Win32 (drive absolute/relative, rooted, UNC, local device, root local device) e como são convertidos para paths NT, com as peculiaridades que geram vulnerabilidades.

## Checklist de estudo

- [ ] Tipos de paths DOS e regras de conversão
- [ ] Prefixos \\?\ e \\.\ e \??\
- [ ] Normalização, trailing dots/espaços
- [ ] Bugs de validação de path em aplicações

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- Posted by James Forshaw, path’ological reverse engineer.
- Background on the Relationship Between Win32 and NT Paths
- Types of DOS Path
- Drive Absolute
- Drive Relative
- Rooted
- Relative
- UNC Absolute
- Local Device
- Root Local Device
- Bypassing Device and UNC Path Checks
- Conclusions
- Example Program

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/046-2016-02-racing-midi-messages-in-chrome.pt-BR.md) · [Próximo post →](../../posts/2016/048-2016-03-exploiting-leaked-thread-handle.pt-BR.md)
