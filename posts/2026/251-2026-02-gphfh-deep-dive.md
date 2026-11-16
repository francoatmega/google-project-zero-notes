# A Deep Dive into the GetProcessHandleFromHwnd API

> **Mergulho na API GetProcessHandleFromHwnd**

| Campo | Valor |
|---|---|
| Nº | 251 |
| Data | 2026-02-26 |
| Autor | James Forshaw |
| Tamanho | ~3103 palavras (~13 min de leitura) |
| Tags | `Windows`, `UI Access`, `PPL` |
| Link | https://projectzero.google/2026/02/gphfh-deep-dive.html |

## Resumo

Histórico da API GetProcessHandleFromHwnd (várias versões) e como abusá-la para sequestrar processo protegido TCB.

## Tópicos para estudar

- [ ] Window messages e handles de processo
- [ ] UI Access
- [ ] Protected Processes

<details><summary>Seções do post original</summary>

- The First Version
- The Second Version
- The Third Version
- The Latest Version
- Hijacking a TCB level Protected Process
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [QuickAssist UAC Bypass](https://github.com/R41N3RZUF477/QuickAssist_UAC_Bypass)
- [Accessing access tokens for uiaccess](https://www.tiraniddo.dev/2019/02/accessing-access-tokens-for-uiaccess.html)
- [Blog post](https://googleprojectzero.blogspot.com/2018/11/)


---
[⬅ Voltar ao índice](../../README.md)
