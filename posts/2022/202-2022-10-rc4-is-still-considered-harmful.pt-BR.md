# 202 · RC4 Is Still Considered Harmful

> **RC4 ainda é considerado nocivo**

🇺🇸 [Read in English](202-2022-10-rc4-is-still-considered-harmful.md)

| | |
|---|---|
| **Data** | 2022-10-27 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~17 min (3993 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Bypass de autenticação](../../TOPICS.pt-BR.md#techniques-auth-bypass) |
| **Palavras-chave** | `kerberos`, `rc4`, `rc4-hmac`, `crypto` |
| **CVEs** | [CVE-2022-33647](https://www.cve.org/CVERecord?id=CVE-2022-33647), [CVE-2022-33679](https://www.cve.org/CVERecord?id=CVE-2022-33679) |
| **Post original** | https://projectzero.google/2022/10/rc4-is-still-considered-harmful.html |

## Resumo

Bugs na implementação Kerberos do Windows com RC4 permitem autenticar como outro usuário, com e sem interceptação.

## Checklist de estudo

- [ ] Kerberos encryption types
- [ ] Fraquezas do RC4-HMAC
- [ ] Ataques on-wire

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

<details><summary>Seções do post original</summary>

- Background
- Windows Kerberos Encryption Implementation
- Exploitation on the Wire (CVE-2022-33647)
- Exploitation without Interception (CVE-2022-33679)
- The Fixes

</details>

## Referências externas citadas

**Blog post / write-up**

- [A bit about kerberos](https://syfuhs.net/a-bit-about-kerberos)
- [Lessons in disabling rc4 in active directory](https://syfuhs.net/lessons-in-disabling-rc4-in-active-directory)
- [Kerberos Armoring (FAST)](https://syfuhs.net/kerberos-fast-armoring)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/201-2022-08-the-quantum-state-of-linux-kernel.pt-BR.md) · [Próximo post →](../../posts/2022/203-2022-11-gregor-samsa-exploiting-java-xml.pt-BR.md)
