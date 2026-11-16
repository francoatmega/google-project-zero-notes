# Using Kerberos for Authentication Relay Attacks

> **Kerberos para ataques de relay de autenticação**

| Campo | Valor |
|---|---|
| Nº | 186 |
| Data | 2021-10-20 |
| Autor | James Forshaw |
| Tamanho | ~11608 palavras (~50 min de leitura) |
| Tags | `Windows`, `Kerberos`, `relay`, `AD` |
| Link | https://projectzero.google/2021/10/using-kerberos-for-authentication-relay.html |

## Resumo

Forshaw mostra que relay de Kerberos é possível em vários protocolos (DCOM, HTTP, MSRPC), discutindo requisitos, SPNs e mitigações.

## Tópicos para estudar

- [ ] Kerberos e AP-REQ
- [ ] Relay attacks (NTLM vs Kerberos)
- [ ] SPNs e channel binding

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Active Directory Certificate Services web enrollment service](https://specterops.io/assets/resources/Certified_Pre-Owned.pdf)
- [Shmat securecomm10](https://www.cs.cornell.edu/~shmat/shmat_securecomm10.pdf)

**Talk / Slides / Vídeo**

- [Sagi Sheinfeld Eyal Karni Yaron Zinar Using Machine in the Middle to Attack Active Directory Authentication Schemes](https://media.defcon.org/DEF%20CON%2029/DEF%20CON%2029%20presentations/Sagi%20Sheinfeld%20Eyal%20Karni%20Yaron%20Zinar%20-%20Using%20Machine-in-the-Middle%20to%20Attack%20Active%20Directory%20Authentication%20Schemes.pdf)

**Blog post / Write-up**

- [Extended Protection for Authentication (EPA)](https://msrc-blog.microsoft.com/2009/12/08/extended-protection-for-authentication/)
- [Krbrelayx unconstrained delegation abuse toolkit](https://dirkjanm.io/krbrelayx-unconstrained-delegation-abuse-toolkit/)
- [Exploiting adidns](https://www.netspi.com/blog/technical/network-penetration-testing/exploiting-adidns/)


---
[⬅ Voltar ao índice](../../README.md)
