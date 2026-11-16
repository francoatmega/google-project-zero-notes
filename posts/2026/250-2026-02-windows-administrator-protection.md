# Bypassing Administrator Protection by Abusing UI Access

> **Bypass do Administrator Protection via UI Access**

| Campo | Valor |
|---|---|
| Nº | 250 |
| Data | 2026-02-12 |
| Autor | James Forshaw |
| Tamanho | ~4111 palavras (~18 min de leitura) |
| Tags | `Windows`, `UAC`, `Administrator Protection`, `UI Access` |
| Link | https://projectzero.google/2026/02/windows-administrator-protection.html |

## Resumo

Causa raiz de 5 dos 9 bypasses do Administrator Protection: implementação de UI Access, diretórios seguros, perfis compartilhados e roubo de token.

## Tópicos para estudar

- [ ] UI Access e UIPI
- [ ] Secure application directories
- [ ] Token stealing

<details><summary>Seções do post original</summary>

- A Question of Accessibility
- Achieving Arbitrary UI Access Execution
- Bypassing the Secure Application Directory Check
- Repurposing an Existing Secure UI Access Executable
- Shared Profile and Environment
- Exploit RAiLaunchAdminProcess
- Access Token Stealing
- Silently Bypass Windows Administrator Protection
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Exploiting environment variables in](https://www.tiraniddo.dev/2017/05/exploiting-environment-variables-in.html)


## Posts do Project Zero citados neste post

- [129 — Calling Local Windows RPC Servers from .NET](../2019/129-2019-12-calling-local-windows-rpc-servers-from.md)

---
[⬅ Voltar ao índice](../../README.md)
