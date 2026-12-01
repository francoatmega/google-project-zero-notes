# 022 · Owning Internet Printing - A Case Study in Modern Software Exploitation

> **Owning Internet Printing - CUPS**

🇺🇸 [Read in English](022-2015-06-owning-internet-printing-case-study-in.md)

| | |
|---|---|
| **Data** | 2015-06-19 |
| **Autor** | Neel Mehta |
| **Tempo de leitura** | ~20 min (4494 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Double free](../../TOPICS.pt-BR.md#bug_classes-double-free) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `cups`, `ipp`, `refcount`, `cupsd-conf` |
| **CVEs** | [CVE-2015-1158](https://www.cve.org/CVERecord?id=CVE-2015-1158), [CVE-2015-1159](https://www.cve.org/CVERecord?id=CVE-2015-1159) |
| **Post original** | https://projectzero.google/2015/06/owning-internet-printing-case-study-in.html |

## Resumo

Neel Mehta explora um over-decrement de reference count no CUPS, construindo primitivas e escapando de restrições até obter execução de código via cupsd.conf, como estudo de caso de exploração moderna contra mitigações.

## Checklist de estudo

- [ ] Internals de alocação de strings do CUPS
- [ ] Bugs de reference count (over-decrement)
- [ ] Exploração lógica: reescrever configuração (SetEnv)
- [ ] Por que mitigações não bastam

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwnable.tw](https://pwnable.tw/) — Wargame permanente mais difícil, focado em exploração de heap e glibc moderna. <sub>CTF / wargame · avançado</sub>
- [how2heap (shellphish)](https://github.com/shellphish/how2heap) — Programas pequenos e executáveis que demonstram cada técnica clássica de exploração do heap da glibc. <sub>lab · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- Abstract
- Summary
- Background
- What is CUPS?
- CUPS String Allocation Internals
- Reference Count Over-Decrement Issue
- Proper IPP Attribute Teardown
- Improper Teardown - Reference Count Over-Decrement (CVE-2015-1158)
- Exploit Strategy
- ACL Implementation
- Use of the Basic Exploit Primitive
- Code Execution Via Changes to 'cupsd.conf'
- SetEnv Directives
- Seeding Library Files on Disk
- Background on IPP (really just HTTP)
- Attack Surface Reduction in CUPS
- XSS and IPP
- CUPS Template Basics
- A Reflected XSS in the Web Interface (CVE-2015-1159)
- Reaching Otherwise Unreachable Schedulers
- Factors Affecting Scope and Impact
- Vulnerability Lifetimes
- Printer Configuration
- Lack of Chroot, and Minimal Sandboxing
- Print Permissions

</details>

## Referências externas citadas

**Blog post / write-up**

- [cups.org/blog.php](http://www.cups.org/blog.php?L1082+I0+Q)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/021-2015-06-dude-wheres-my-heap.pt-BR.md) · [Próximo post →](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.pt-BR.md)
