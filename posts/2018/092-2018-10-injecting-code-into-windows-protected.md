# Injecting Code into Windows Protected Processes using COM - Part 1

> **Injetando código em Protected Processes via COM - Parte 1**

| Campo | Valor |
|---|---|
| Nº | 092 |
| Data | 2018-10-16 |
| Autor | James Forshaw |
| Tamanho | ~4881 palavras (~21 min de leitura) |
| Tags | `Windows`, `PPL`, `COM`, `code integrity` |
| Link | https://projectzero.google/2018/10/injecting-code-into-windows-protected.html |

## Resumo

Técnica que combina vários bugs para injetar código arbitrário em processo PPL-WindowsTCB, envolvendo NGEN e KnownDlls.

## Tópicos para estudar

- [ ] Protected Processes / PPL
- [ ] Code Integrity e assinaturas
- [ ] KnownDlls e section objects
- [ ] NGEN como alvo

<details><summary>Seções do post original</summary>

- Background on Windows Protected Processes
- Finding New Targets
- Injecting Arbitrary Code Into NGEN
- KnownDlls and Protected Processes.
- Elevating to PPL-Windows TCB
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Recon Montreal 2018](https://recon.cx/2018/montreal/)

**Blog post / Write-up**

- [Windows Security Service Criteria](https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria)


## Posts do Project Zero citados neste post

- [070 — Exploiting .NET Managed DCOM](../2017/070-2017-04-exploiting-net-managed-dcom.md)
- [074 — Bypassing VirtualBox Process Hardening on Windows](../2017/074-2017-08-bypassing-virtualbox-process-hardening.md)
- [087 — Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege](087-2018-08-windows-exploitation-tricks-exploiting.md)

---
[⬅ Voltar ao índice](../../README.md)
