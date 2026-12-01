# 108 · Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager

> **Classe de bugs lógicos: Access Mode Mismatch no IO Manager**

🇺🇸 [Read in English](108-2019-03-windows-kernel-logic-bug-class-access.md)

| | |
|---|---|
| **Data** | 2019-03-14 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~22 min (5041 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `previousmode`, `requestormode`, `io-manager`, `irp`, `drivers`, `bug-class` |
| **CVEs** | [CVE-2016-3219](https://www.cve.org/CVERecord?id=CVE-2016-3219), [CVE-2018-0749](https://www.cve.org/CVERecord?id=CVE-2018-0749) |
| **Post original** | https://projectzero.google/2019/03/windows-kernel-logic-bug-class-access.html |

## Resumo

Forshaw descreve uma classe de bugs em drivers Windows: confiar em PreviousMode/RequestorMode quando requisições de IO são iniciadas pelo kernel em nome de usuário, levando a EoP; exemplos em WS2IFSL, NPFS.

## Checklist de estudo

- [ ] PreviousMode e checagem de acesso
- [ ] IRP e IO Manager
- [ ] Receivers vs. initiators
- [ ] Trabalho conjunto com a Microsoft

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

## Leia antes

- [🟡 035 Mitigações de symbolic links no Windows 10](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10")

## Leia depois (posts posteriores que citam este)

- [🟡 124 Windows Exploitation Tricks: spoofing do PID do cliente de named pipe](../../posts/2019/124-2019-09-windows-exploitation-tricks-spoofing.pt-BR.md "Windows Exploitation Tricks: spoofing do PID do cliente de named pipe")
- [🟡 172 Caçando bugs em mini-filter drivers do Windows](../../posts/2021/172-2021-01-hunting-for-bugs-in-windows-mini-filter.pt-BR.md "Caçando bugs em mini-filter drivers do Windows")

<details><summary>Seções do post original</summary>

- Technical Background
- Previous Access Mode
- IO Manager Access Checking
- IO Device Parsing
- Defining the Bug Class
- Examples
- Receivers
- WS2IFSL
- NPFS
- Initiators
- NTOSKRNL NtSetInformationFile FileRenameInformation Class
- SMBv2 Server Driver
- Next Steps
- Conclusions

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.pt-BR.md) · [Próximo post →](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.pt-BR.md)
