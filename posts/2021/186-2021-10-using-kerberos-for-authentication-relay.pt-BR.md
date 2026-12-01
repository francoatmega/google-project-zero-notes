# 186 · Using Kerberos for Authentication Relay Attacks

> **Kerberos para ataques de relay de autenticação**

🇺🇸 [Read in English](186-2021-10-using-kerberos-for-authentication-relay.md)

| | |
|---|---|
| **Data** | 2021-10-20 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~50 min (11417 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Relay de autenticação](../../TOPICS.pt-BR.md#techniques-auth-relay) |
| **Palavras-chave** | `kerberos`, `ap-req`, `spn`, `channel-binding`, `dcom`, `active-directory` |
| **CVEs** | [CVE-2021-36942](https://www.cve.org/CVERecord?id=CVE-2021-36942) |
| **Post original** | https://projectzero.google/2021/10/using-kerberos-for-authentication-relay.html |

## Resumo

Forshaw mostra que relay de Kerberos é possível em vários protocolos (DCOM, HTTP, MSRPC), discutindo requisitos, SPNs e mitigações.

## Checklist de estudo

- [ ] Kerberos e AP-REQ
- [ ] Relay attacks (NTLM vs Kerberos)
- [ ] SPNs e channel binding

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 187 Windows Exploitation Tricks: relay de autenticação DCOM](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.pt-BR.md "Windows Exploitation Tricks: relay de autenticação DCOM")

<details><summary>Seções do post original</summary>

- Background
- Why are there no Kerberos Relay Attacks?
- Kerberos Relay Requirements
- Sniffing and Proxying Traffic
- IPSec and AuthIP
- MSRPC
- DCOM
- HTTP
- WinINET (Internet Explorer 11)
- WinHTTP (WebDAV WebClient)
- Chromium M93
- Firefox 91
- .NET Framework 4.8
- .NET 5.0
- .NET 6.0
- HTTP Overview
- LDAP
- SMB
- Marshaled Target Information SPN
- Microsoft's Response to the Research
- Available Mitigations
- Conclusions

</details>

## Referências externas citadas

**Paper / PDF**

- [Active Directory Certificate Services web enrollment service](https://specterops.io/assets/resources/Certified_Pre-Owned.pdf)
- [Shmat securecomm10](https://www.cs.cornell.edu/~shmat/shmat_securecomm10.pdf)

**Talk / slides / vídeo**

- [Sagi Sheinfeld Eyal Karni Yaron Zinar Using Machine in the Middle to Attack Active Directory Authentication Schemes](https://media.defcon.org/DEF%20CON%2029/DEF%20CON%2029%20presentations/Sagi%20Sheinfeld%20Eyal%20Karni%20Yaron%20Zinar%20-%20Using%20Machine-in-the-Middle%20to%20Attack%20Active%20Directory%20Authentication%20Schemes.pdf)

**Blog post / write-up**

- [Extended Protection for Authentication (EPA)](https://msrc-blog.microsoft.com/2009/12/08/extended-protection-for-authentication/)
- [Krbrelayx unconstrained delegation abuse toolkit](https://dirkjanm.io/krbrelayx-unconstrained-delegation-abuse-toolkit/)
- [Exploiting adidns](https://www.netspi.com/blog/technical/network-penetration-testing/exploiting-adidns/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md) · [Próximo post →](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.pt-BR.md)
