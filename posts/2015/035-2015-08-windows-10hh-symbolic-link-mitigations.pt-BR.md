# 035 · Windows 10^H^H Symbolic Link Mitigations

> **Mitigações de symbolic links no Windows 10**

🇺🇸 [Read in English](035-2015-08-windows-10hh-symbolic-link-mitigations.md)

| | |
|---|---|
| **Data** | 2015-08-25 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~7 min (1643 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Abuso de symbolic links](../../TOPICS.pt-BR.md#techniques-symlink-abuse), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `symbolic-links`, `object-manager`, `registry`, `mount-points`, `junctions` |
| **CVEs** | [CVE-2014-0568](https://www.cve.org/CVERecord?id=CVE-2014-0568), [CVE-2014-6322](https://www.cve.org/CVERecord?id=CVE-2014-6322), [CVE-2015-0055](https://www.cve.org/CVERecord?id=CVE-2015-0055), [CVE-2015-2428](https://www.cve.org/CVERecord?id=CVE-2015-2428), [CVE-2015-2429](https://www.cve.org/CVERecord?id=CVE-2015-2429), [CVE-2015-2430](https://www.cve.org/CVERecord?id=CVE-2015-2430) |
| **Post original** | https://projectzero.google/2015/08/windows-10hh-symbolic-link-mitigations.html |

## Resumo

Forshaw descreve os tipos de symbolic links do Windows (Object Manager, registry, NTFS mount points), como são usados em ataques de EoP/sandbox escape e as mitigações introduzidas pela Microsoft.

## Checklist de estudo

- [ ] Object Manager symbolic links
- [ ] Registry key symbolic links
- [ ] NTFS mount points / junctions
- [ ] TOCTOU e resource planting
- [ ] Mitigações para processos sandboxed

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas para testar symbolic links, mount points e oplocks no Windows (arquivado).

## Leia depois (posts posteriores que citam este)

- [🟡 040 Drivers Windows são complicados (TrueCrypt)](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.pt-BR.md "Drivers Windows são complicados (TrueCrypt)")
- [🟡 043 Between a Rock and a Hard Link](../../posts/2015/043-2015-12-between-rock-and-hard-link.pt-BR.md "Between a Rock and a Hard Link")
- [🟡 055 A Shadow of our Former Self (shadow object directories)](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.pt-BR.md "A Shadow of our Former Self (shadow object directories)")
- [🟢 059 Breaking the Chain - mitigando Win32k no Chrome](../../posts/2016/059-2016-11-breaking-chain.pt-BR.md "Breaking the Chain - mitigando Win32k no Chrome")
- [🟡 108 Classe de bugs lógicos: Access Mode Mismatch no IO Manager](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.pt-BR.md "Classe de bugs lógicos: Access Mode Mismatch no IO Manager")

<details><summary>Seções do post original</summary>

- Quick Overview of Windows Symbolic Link Support
- Object Manager Symbolic Links
- Registry Key Symbolic Links
- NTFS Mount Points
- Technical Details of Mitigations
- Registry Key Symbolic Link Mitigation (CVE-2015-2429)
- Object Manager Symbolic Link Mitigation (CVE-2015-2428)
- NTFS Mount Point Mitigation (CVE-2015-2430)
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [presentation (Vimeo)](https://vimeo.com/album/3416096/video/133002251)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md) · [Próximo post →](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.pt-BR.md)
