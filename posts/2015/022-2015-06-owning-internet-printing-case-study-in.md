# Owning Internet Printing - A Case Study in Modern Software Exploitation

> **Owning Internet Printing - CUPS**

| Campo | Valor |
|---|---|
| Nº | 022 |
| Data | 2015-06-19 |
| Autor | Neel Mehta |
| Tamanho | ~4494 palavras (~20 min de leitura) |
| Tags | `Linux`, `CUPS`, `refcount`, `exploit` |
| Link | https://projectzero.google/2015/06/owning-internet-printing-case-study-in.html |

## Resumo

Neel Mehta explora um over-decrement de reference count no CUPS, construindo primitivas e escapando de restrições até obter execução de código via cupsd.conf, como estudo de caso de exploração moderna contra mitigações.

## Tópicos para estudar

- [ ] Internals de alocação de strings do CUPS
- [ ] Bugs de reference count (over-decrement)
- [ ] Exploração lógica: reescrever configuração (SetEnv)
- [ ] Por que mitigações não bastam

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [cups.org/blog.php](http://www.cups.org/blog.php?L1082+I0+Q)


---
[⬅ Voltar ao índice](../../README.md)
