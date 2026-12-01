# 007 · More Mac OS X and iPhone sandbox escapes and kernel bugs

> **Mais sandbox escapes e bugs de kernel OS X/iOS**

🇺🇸 [Read in English](007-2014-10-more-mac-os-x-and-iphone-sandbox.md)

| | |
|---|---|
| **Data** | 2014-10-01 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~3 min (637 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Técnicas** | [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `iokit`, `xnu`, `kaslr` |
| **CVEs** | [CVE-2014-4394](https://www.cve.org/CVERecord?id=CVE-2014-4394), [CVE-2014-4395](https://www.cve.org/CVERecord?id=CVE-2014-4395), [CVE-2014-4396](https://www.cve.org/CVERecord?id=CVE-2014-4396), [CVE-2014-4397](https://www.cve.org/CVERecord?id=CVE-2014-4397), [CVE-2014-4399](https://www.cve.org/CVERecord?id=CVE-2014-4399), [CVE-2014-4400](https://www.cve.org/CVERecord?id=CVE-2014-4400), [CVE-2014-4401](https://www.cve.org/CVERecord?id=CVE-2014-4401), [CVE-2014-4403](https://www.cve.org/CVERecord?id=CVE-2014-4403) |
| **Post original** | https://projectzero.google/2014/10/more-mac-os-x-and-iphone-sandbox.html |

## Resumo

Resumo de bugs corrigidos no OS X 10.9.5/iOS 8 encontrados por auditoria manual de código e análise binária: bypass de KASLR por baixa randomização, bugs em IOKit e escapes de sandbox. Cada item linka o PoC no tracker.

## Checklist de estudo

- [ ] KASLR bypass por randomização insuficiente do heap inicial
- [ ] Bugs de drivers IOKit acessíveis do sandbox
- [ ] Auditoria manual de código vs. análise binária
- [ ] Uso de PoCs públicos para estudo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 012 Encontrando e explorando vulnerabilidades no ntpd](../../posts/2015/012-2015-01-finding-and-exploiting-ntpd.pt-BR.md "Encontrando e explorando vulnerabilidades no ntpd")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/006-2014-09-exploiting-cve-2014-0556-in-flash.pt-BR.md) · [Próximo post →](../../posts/2014/008-2014-10-did-man-with-no-name-feel-insecure.pt-BR.md)
