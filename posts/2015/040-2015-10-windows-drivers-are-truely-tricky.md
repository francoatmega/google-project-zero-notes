# Windows Drivers are True’ly Tricky

> **Drivers Windows são complicados (TrueCrypt)**

| Campo | Valor |
|---|---|
| Nº | 040 |
| Data | 2015-10-15 |
| Autor | James Forshaw |
| Tamanho | ~2588 palavras (~11 min de leitura) |
| Tags | `Windows`, `driver`, `DosDevices`, `EoP` |
| Link | https://projectzero.google/2015/10/windows-drivers-are-truely-tricky.html |

## Resumo

Bug no driver do TrueCrypt que permite a um usuário comum (ou sandbox de baixa integridade) remapear o drive do sistema e escalar para SYSTEM/kernel, explicando a história do DosDevices e por que a auditoria anterior perdeu o bug.

## Tópicos para estudar

- [ ] DosDevices e mapeamento de letras de drive
- [ ] Contexto de usuário em drivers
- [ ] Auditoria de drivers de terceiros

<details><summary>Seções do post original</summary>

- The History of DosDevices
- Details of the Vulnerability
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [ISec Final Open Crypto Audit Project TrueCrypt Security Assessment](https://opencryptoaudit.org/reports/iSec_Final_Open_Crypto_Audit_Project_TrueCrypt_Security_Assessment.pdf)


## Posts do Project Zero citados neste post

- [035 — Windows 10^H^H Symbolic Link Mitigations](035-2015-08-windows-10hh-symbolic-link-mitigations.md)

---
[⬅ Voltar ao índice](../../README.md)
