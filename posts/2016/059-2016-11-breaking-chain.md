# Breaking the Chain

> **Breaking the Chain - mitigando Win32k no Chrome**

| Campo | Valor |
|---|---|
| Nº | 059 |
| Data | 2016-11-29 |
| Autor | James Forshaw |
| Tamanho | ~2756 palavras (~12 min de leitura) |
| Tags | `Windows`, `Chrome`, `Win32k`, `mitigações` |
| Link | https://projectzero.google/2016/11/breaking-chain.html |

## Resumo

Forshaw descreve o trabalho para desabilitar chamadas Win32k em processos do Chrome (incluindo Flash/PPAPI), reduzindo superfície de ataque do kernel acessível do sandbox.

## Tópicos para estudar

- [ ] Win32k lockdown (System Call Disable Policy)
- [ ] Superfície do kernel a partir do renderer
- [ ] Desafios com Flash e DRM

<details><summary>Seções do post original</summary>

- The Problem with Win32k
- The Problems with Flash in Chrome
- Analysing the Problem
- Doomed Rights Management
- Avoiding #yolosec
- Wrap Up
- Thanks

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Disclosing vulnerabilities to protect](https://security.googleblog.com/2016/10/disclosing-vulnerabilities-to-protect.html)
- [Trustworthy Computing Memo](https://www.wired.com/2002/01/bill-gates-trustworthy-computing/)


## Posts do Project Zero citados neste post

- [027 — Significant Flash exploit mitigations are live in v18.0.0.209](../2015/027-2015-07-significant-flash-exploit-mitigations.md)
- [035 — Windows 10^H^H Symbolic Link Mitigations](../2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md)

---
[⬅ Voltar ao índice](../../README.md)
