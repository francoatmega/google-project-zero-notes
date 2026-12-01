# 162 · Enter the Vault: Authentication Issues in HashiCorp Vault

🇧🇷 [Leia em português](162-2020-10-enter-the-vault-auth-issues-hashicorp-vault.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-10-06 |
| **Author** | Felix Wilhelm |
| **Reading time** | ~17 min (3947 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Cloud](../../TOPICS.md#components-cloud) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Authentication bypass](../../TOPICS.md#techniques-auth-bypass) |
| **Keywords** | `hashicorp-vault`, `aws`, `gcp`, `sts`, `go` |
| **CVEs** | [CVE-2020-16250](https://www.cve.org/CVERecord?id=CVE-2020-16250) |
| **Original post** | https://projectzero.google/2020/10/enter-the-vault-auth-issues-hashicorp-vault.html |

## Summary

Felix Wilhelm shows two authentication bypasses in Vault (the aws and gcp methods): abusing sts:GetCallerIdentity and identity confusion, illustrating bugs in "cloud-native" software.

## Study checklist

- [ ] Vault authentication methods
- [ ] AWS STS GetCallerIdentity
- [ ] Identity request forgery
- [ ] Logic bugs in Go/cloud code

<details><summary>Sections of the original post</summary>

- Introduction
- Authenticating to Vault
- sts:GetCallerIdentity
- STS (Caller) Identity Theft
- Exploiting Vault-on-GCP
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [Jwt json web token security](https://research.securitum.com/jwt-json-web-token-security/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/161-2020-10-announcing-fuzzilli-research-grant.md) · [Next post →](../../posts/2020/163-2020-11-oops-i-missed-it-again.md)
