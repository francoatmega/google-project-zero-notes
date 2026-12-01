# 043 · Between a Rock and a Hard Link

> **Between a Rock and a Hard Link**

🇺🇸 [Read in English](043-2015-12-between-rock-and-hard-link.md)

| | |
|---|---|
| **Data** | 2015-12-04 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~8 min (1739 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de symbolic links](../../TOPICS.pt-BR.md#techniques-symlink-abuse), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `ntfs`, `hard-links`, `mozilla-maintenance-service` |
| **CVEs** | [CVE-2015-4446](https://www.cve.org/CVERecord?id=CVE-2015-4446), [CVE-2015-4481](https://www.cve.org/CVERecord?id=CVE-2015-4481), [CVE-2015-6113](https://www.cve.org/CVERecord?id=CVE-2015-6113) |
| **Post original** | https://projectzero.google/2015/12/between-rock-and-hard-link.html |

## Resumo

Explica hard links NTFS como primitiva para explorar sobrescritas privilegiadas de arquivo (ex.: Mozilla Maintenance Service), e as mudanças da Microsoft para limitar o uso a partir de sandboxes.

## Checklist de estudo

- [ ] NTFS hard links: prós e contras
- [ ] Privileged file overwrite
- [ ] Exploit no Mozilla Maintenance Service

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. <sub>ferramenta · intermediário</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas para testar symbolic links, mount points e oplocks no Windows (arquivado).

## Leia antes

- [🟡 035 Mitigações de symbolic links no Windows 10](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10")

## Leia depois (posts posteriores que citam este)

- [🔴 074 Bypass do hardening de processos do VirtualBox no Windows](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md "Bypass do hardening de processos do VirtualBox no Windows")
- [🟡 111 Windows Exploitation Tricks: abusando do debugger user-mode](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.pt-BR.md "Windows Exploitation Tricks: abusando do debugger user-mode")

<details><summary>Seções do post original</summary>

- NTFS Hard Links
- Pros
- Cons
- Quick Exploit, Mozilla Maintenance Service
- So What’s Changed?
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [44con](http://44con.com/)

**Blog post / write-up**

- [Symboliclink testing tools](https://github.com/google/symboliclink-testing-tools)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.pt-BR.md) · [Próximo post →](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.pt-BR.md)
