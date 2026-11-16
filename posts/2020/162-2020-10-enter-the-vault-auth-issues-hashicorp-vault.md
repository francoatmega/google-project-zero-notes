# Enter the Vault: Authentication Issues in HashiCorp Vault

> **Enter the Vault: autenticação no HashiCorp Vault**

| Campo | Valor |
|---|---|
| Nº | 162 |
| Data | 2020-10-06 |
| Autor | Felix Wilhelm |
| Tamanho | ~3947 palavras (~17 min de leitura) |
| Tags | `cloud`, `AWS`, `GCP`, `auth bypass` |
| Link | https://projectzero.google/2020/10/enter-the-vault-auth-issues-hashicorp-vault.html |

## Resumo

Felix Wilhelm mostra dois bypasses de autenticação no Vault (métodos aws e gcp): abuso de sts:GetCallerIdentity e confusão de identidade, ilustrando bugs em software "cloud-native".

## Tópicos para estudar

- [ ] Métodos de autenticação do Vault
- [ ] AWS STS GetCallerIdentity
- [ ] Server-side request forgery de identidade
- [ ] Bugs lógicos em Go/cloud

<details><summary>Seções do post original</summary>

- Introduction
- Authenticating to Vault
- sts:GetCallerIdentity
- STS (Caller) Identity Theft
- Exploiting Vault-on-GCP
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Jwt json web token security](https://research.securitum.com/jwt-json-web-token-security/)


---
[⬅ Voltar ao índice](../../README.md)
