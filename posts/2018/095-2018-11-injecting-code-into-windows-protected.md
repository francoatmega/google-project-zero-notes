# Injecting Code into Windows Protected Processes using COM - Part 2

> **Injetando código em Protected Processes via COM - Parte 2**

| Campo | Valor |
|---|---|
| Nº | 095 |
| Data | 2018-11-30 |
| Autor | James Forshaw |
| Tamanho | ~4279 palavras (~19 min de leitura) |
| Tags | `Windows`, `PP`, `COM`, `WerFaultSecure` |
| Link | https://projectzero.google/2018/11/injecting-code-into-windows-protected.html |

## Resumo

Estende a técnica para Protected Processes completos (PP-WindowsTCB) abusando de internals de COM remoting (DoCallback) e WerFaultSecure.

## Tópicos para estudar

- [ ] COM remoting internals
- [ ] IRundown::DoCallback
- [ ] WerFaultSecure

<details><summary>Seções do post original</summary>

- Finding a New Target
- Digging into COM Remoting Internals
- Abusing DoCallback
- Using WerFaultSecure for its Original Purpose
- Putting it All Together
- Wrapping Up

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [NoSuchCon about PPL](http://www.nosuchcon.org/talks/2014/D3_05_Alex_ionescu_Breaking_protected_processes.pdf)

**Blog post / Write-up**

- [Windows Defender System Guard](https://cloudblogs.microsoft.com/microsoftsecure/2018/04/19/introducing-windows-defender-system-guard-runtime-attestation/)


## Posts do Project Zero citados neste post

- [011 — Internet Explorer EPM Sandbox Escape CVE-2014-6350](../2014/011-2014-12-internet-explorer-epm-sandbox-escape.md)
- [087 — Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege](087-2018-08-windows-exploitation-tricks-exploiting.md)
- [092 — Injecting Code into Windows Protected Processes using COM - Part 1](092-2018-10-injecting-code-into-windows-protected.md)

---
[⬅ Voltar ao índice](../../README.md)
