# 162 · Enter the Vault: Authentication Issues in HashiCorp Vault

> **Enter the Vault: autenticação no HashiCorp Vault**

🇺🇸 [Read in English](162-2020-10-enter-the-vault-auth-issues-hashicorp-vault.md)

| | |
|---|---|
| **Data** | 2020-10-06 |
| **Autor** | Felix Wilhelm |
| **Tempo de leitura** | ~17 min (3947 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Cloud](../../TOPICS.pt-BR.md#components-cloud) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Bypass de autenticação](../../TOPICS.pt-BR.md#techniques-auth-bypass) |
| **Palavras-chave** | `hashicorp-vault`, `aws`, `gcp`, `sts`, `go` |
| **CVEs** | [CVE-2020-16250](https://www.cve.org/CVERecord?id=CVE-2020-16250) |
| **Post original** | https://projectzero.google/2020/10/enter-the-vault-auth-issues-hashicorp-vault.html |

## Resumo

Felix Wilhelm mostra dois bypasses de autenticação no Vault (métodos aws e gcp): abuso de sts:GetCallerIdentity e confusão de identidade, ilustrando bugs em software "cloud-native".

## Checklist de estudo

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

## Referências externas citadas

**Blog post / write-up**

- [Jwt json web token security](https://research.securitum.com/jwt-json-web-token-security/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/161-2020-10-announcing-fuzzilli-research-grant.pt-BR.md) · [Próximo post →](../../posts/2020/163-2020-11-oops-i-missed-it-again.pt-BR.md)
