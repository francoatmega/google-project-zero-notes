# 186 · Using Kerberos for Authentication Relay Attacks

🇧🇷 [Leia em português](186-2021-10-using-kerberos-for-authentication-relay.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-10-20 |
| **Author** | James Forshaw |
| **Reading time** | ~50 min (11417 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Network stack & protocols](../../TOPICS.md#components-network), [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Authentication relay](../../TOPICS.md#techniques-auth-relay) |
| **Keywords** | `kerberos`, `ap-req`, `spn`, `channel-binding`, `dcom`, `active-directory` |
| **CVEs** | [CVE-2021-36942](https://www.cve.org/CVERecord?id=CVE-2021-36942) |
| **Original post** | https://projectzero.google/2021/10/using-kerberos-for-authentication-relay.html |

## Summary

Forshaw shows that Kerberos relay is possible over several protocols (DCOM, HTTP, MSRPC), discussing requirements, SPNs and mitigations.

## Study checklist

- [ ] Kerberos and AP-REQ
- [ ] Relay attacks (NTLM vs. Kerberos)
- [ ] SPNs and channel binding

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. <sub>tool · intermediate</sub>

## Read next (later posts that cite this one)

- [🟡 187 Windows Exploitation Tricks: Relaying DCOM Authentication](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.md "Windows Exploitation Tricks: Relaying DCOM Authentication")

<details><summary>Sections of the original post</summary>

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

## External references cited

**Paper / PDF**

- [Active Directory Certificate Services web enrollment service](https://specterops.io/assets/resources/Certified_Pre-Owned.pdf)
- [Shmat securecomm10](https://www.cs.cornell.edu/~shmat/shmat_securecomm10.pdf)

**Talk / slides / video**

- [Sagi Sheinfeld Eyal Karni Yaron Zinar Using Machine in the Middle to Attack Active Directory Authentication Schemes](https://media.defcon.org/DEF%20CON%2029/DEF%20CON%2029%20presentations/Sagi%20Sheinfeld%20Eyal%20Karni%20Yaron%20Zinar%20-%20Using%20Machine-in-the-Middle%20to%20Attack%20Active%20Directory%20Authentication%20Schemes.pdf)

**Blog post / write-up**

- [Extended Protection for Authentication (EPA)](https://msrc-blog.microsoft.com/2009/12/08/extended-protection-for-authentication/)
- [Krbrelayx unconstrained delegation abuse toolkit](https://dirkjanm.io/krbrelayx-unconstrained-delegation-abuse-toolkit/)
- [Exploiting adidns](https://www.netspi.com/blog/technical/network-penetration-testing/exploiting-adidns/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.md) · [Next post →](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.md)
