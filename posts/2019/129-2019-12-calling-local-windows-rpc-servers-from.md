# Calling Local Windows RPC Servers from .NET

> **Chamando servidores RPC locais do Windows via .NET**

| Campo | Valor |
|---|---|
| Nº | 129 |
| Data | 2019-12-17 |
| Autor | James Forshaw |
| Tamanho | ~3742 palavras (~16 min de leitura) |
| Tags | `Windows`, `RPC`, `ferramentas`, `UAC` |
| Link | https://projectzero.google/2019/12/calling-local-windows-rpc-servers-from.html |

## Resumo

Forshaw apresenta ferramentas (NtObjectManager) para gerar clientes RPC em .NET a partir de servidores locais, com exemplo de UAC bypass.

## Tópicos para estudar

- [ ] ALPC/RPC local
- [ ] Parsing de interfaces NDR
- [ ] PowerShell para pesquisa
- [ ] UAC bypass

<details><summary>Seções do post original</summary>

- Background
- Has it Been Done Before?
- RPC View
- RPCForge
- SMBLibrary
- The Implementation
- Worked Example - UAC Bypass
- Overview
- Using PowerShell to Exploit
- Using RPC Clients from C#

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Here](http://www.powerofcommunity.net/poc2019/James.pdf)
- [PacSec on Local RPC](https://pacsec.jp/psj17/PSJ2017_Rouault_Imbert_alpc_rpc_pacsec.pdf)

**Blog post / Write-up**

- [Sandbox attacksurface analysis tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools)


## Posts do Project Zero citados neste post

- [111 — Windows Exploitation Tricks: Abusing the User-Mode Debugger](111-2019-04-windows-exploitation-tricks-abusing.md)

---
[⬅ Voltar ao índice](../../README.md)
