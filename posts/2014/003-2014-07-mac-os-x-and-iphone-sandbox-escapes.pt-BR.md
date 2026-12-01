# 003 · Mac OS X and iPhone sandbox escapes

> **Sandbox escapes no OS X/iOS**

🇺🇸 [Read in English](003-2014-07-mac-os-x-and-iphone-sandbox-escapes.md)

| | |
|---|---|
| **Data** | 2014-07-30 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~2 min (361 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Kernel](../../TOPICS.pt-BR.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `iokit`, `bug-tracker`, `poc` |
| **Post original** | https://projectzero.google/2014/07/mac-os-x-and-iphone-sandbox-escapes.html |

## Resumo

Post curto que explica o processo do Project Zero para tornar bugs públicos após o patch, usando como exemplo uma leva de sandbox escapes e bugs de kernel no OS X e iOS corrigidos pela Apple. Aponta as issues no tracker com PoCs.

## Checklist de estudo

- [ ] Processo de publicação de bugs após o patch
- [ ] Sandbox escapes no OS X/iOS via serviços privilegiados
- [ ] Bugs de kernel (IOKit) acessíveis a partir do sandbox
- [ ] Ler PoCs no bug tracker como material de estudo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟢 001 Anúncio do Project Zero](../../posts/2014/001-2014-07-announcing-project-zero.pt-BR.md "Anúncio do Project Zero")

## Leia depois (posts posteriores que citam este)

- [🟡 012 Encontrando e explorando vulnerabilidades no ntpd](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.pt-BR.md "Encontrando e explorando vulnerabilidades no ntpd")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/002-2014-07-pwn4fun-spring-2014-safari-part-i.pt-BR.md) · [Próximo post →](../../posts/2014/004-2014-08-what-does-pointer-look-like-anyway.pt-BR.md)
