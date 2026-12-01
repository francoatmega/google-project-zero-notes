# 040 · Windows Drivers are True’ly Tricky

> **Drivers Windows são complicados (TrueCrypt)**

🇺🇸 [Read in English](040-2015-10-windows-drivers-are-truely-tricky.md)

| | |
|---|---|
| **Data** | 2015-10-15 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~11 min (2588 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de symbolic links](../../TOPICS.pt-BR.md#techniques-symlink-abuse), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `truecrypt`, `dosdevices`, `drivers` |
| **Post original** | https://projectzero.google/2015/10/windows-drivers-are-truely-tricky.html |

## Resumo

Bug no driver do TrueCrypt que permite a um usuário comum (ou sandbox de baixa integridade) remapear o drive do sistema e escalar para SYSTEM/kernel, explicando a história do DosDevices e por que a auditoria anterior perdeu o bug.

## Checklist de estudo

- [ ] DosDevices e mapeamento de letras de drive
- [ ] Contexto de usuário em drivers
- [ ] Auditoria de drivers de terceiros

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. <sub>ferramenta · intermediário</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟡 035 Mitigações de symbolic links no Windows 10](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10")

## Leia depois (posts posteriores que citam este)

- [🟡 055 A Shadow of our Former Self (shadow object directories)](../../posts/2016/055-2016-08-a-shadow-of-our-former-self.pt-BR.md "A Shadow of our Former Self (shadow object directories)")

<details><summary>Seções do post original</summary>

- The History of DosDevices
- Details of the Vulnerability
- Conclusions

</details>

## Referências externas citadas

**Paper / PDF**

- [ISec Final Open Crypto Audit Project TrueCrypt Security Assessment](https://opencryptoaudit.org/reports/iSec_Final_Open_Crypto_Audit_Project_TrueCrypt_Security_Assessment.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.pt-BR.md) · [Próximo post →](../../posts/2015/041-2015-11-hack-galaxy-hunting-bugs-in-samsung.pt-BR.md)
