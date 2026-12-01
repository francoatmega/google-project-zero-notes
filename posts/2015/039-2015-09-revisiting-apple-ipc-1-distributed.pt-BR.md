# 039 · Revisiting Apple IPC: (1) Distributed Objects

> **Revisitando Apple IPC (1): Distributed Objects**

🇺🇸 [Read in English](039-2015-09-revisiting-apple-ipc-1-distributed.md)

| | |
|---|---|
| **Data** | 2015-09-28 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~9 min (2094 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `distributed-objects`, `objective-c`, `xpc`, `mig` |
| **CVEs** | [CVE-2015-5754](https://www.cve.org/CVERecord?id=CVE-2015-5754), [CVE-2015-5784](https://www.cve.org/CVERecord?id=CVE-2015-5784) |
| **Post original** | https://projectzero.google/2015/09/revisiting-apple-ipc-1-distributed_28.html |

## Resumo

Ian Beer revisita mecanismos de IPC do OS X/iOS, começando por Distributed Objects (Objective-C), mostrando como objetos remotos podem ser abusados para execução de código em processos privilegiados.

## Checklist de estudo

- [ ] Mecanismos de IPC da Apple (XPC, MIG, Mach, DO)
- [ ] Distributed Objects e proxies Objective-C
- [ ] Desserialização / chamadas remotas inseguras

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>

## Leia antes

- [🟡 032 Atacando engines ECMAScript com redefinição](../../posts/2015/032-2015-08-attacking-ecmascript-engines-with.pt-BR.md "Atacando engines ECMAScript com redefinição")

## Referências externas citadas

**Talk / slides / vídeo**

- [IanBeer JSS Slides](http://thecyberwire.com/events/docs/IanBeer_JSS_Slides.pdf)
- [Jailbreak security summit 2015 ian beer](http://www.thecyberwire.com/events/jailbreak-security-summit-2015-ian-beer.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.pt-BR.md) · [Próximo post →](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.pt-BR.md)
