# RC4 Is Still Considered Harmful

> **RC4 ainda é considerado nocivo**

| Campo | Valor |
|---|---|
| Nº | 202 |
| Data | 2022-10-27 |
| Autor | James Forshaw |
| Tamanho | ~3993 palavras (~17 min de leitura) |
| Tags | `Windows`, `Kerberos`, `criptografia` |
| Link | https://projectzero.google/2022/10/rc4-is-still-considered-harmful.html |

## Resumo

Bugs na implementação Kerberos do Windows com RC4 permitem autenticar como outro usuário, com e sem interceptação.

## Tópicos para estudar

- [ ] Kerberos encryption types
- [ ] Fraquezas do RC4-HMAC
- [ ] Ataques on-wire

<details><summary>Seções do post original</summary>

- Background
- Windows Kerberos Encryption Implementation
- Exploitation on the Wire (CVE-2022-33647)
- Exploitation without Interception (CVE-2022-33679)
- The Fixes

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [A bit about kerberos](https://syfuhs.net/a-bit-about-kerberos)
- [Lessons in disabling rc4 in active directory](https://syfuhs.net/lessons-in-disabling-rc4-in-active-directory)
- [Kerberos Armoring (FAST)](https://syfuhs.net/kerberos-fast-armoring)


---
[⬅ Voltar ao índice](../../README.md)
