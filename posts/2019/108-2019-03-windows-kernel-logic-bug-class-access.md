# Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager

> **Classe de bugs lógicos: Access Mode Mismatch no IO Manager**

| Campo | Valor |
|---|---|
| Nº | 108 |
| Data | 2019-03-14 |
| Autor | James Forshaw |
| Tamanho | ~5041 palavras (~22 min de leitura) |
| Tags | `Windows kernel`, `logic bug`, `drivers` |
| Link | https://projectzero.google/2019/03/windows-kernel-logic-bug-class-access.html |

## Resumo

Forshaw descreve uma classe de bugs em drivers Windows: confiar em PreviousMode/RequestorMode quando requisições de IO são iniciadas pelo kernel em nome de usuário, levando a EoP; exemplos em WS2IFSL, NPFS.

## Tópicos para estudar

- [ ] PreviousMode e checagem de acesso
- [ ] IRP e IO Manager
- [ ] Receivers vs. initiators
- [ ] Trabalho conjunto com a Microsoft

<details><summary>Seções do post original</summary>

- Technical Background
- Previous Access Mode
- IO Manager Access Checking
- IO Device Parsing
- Defining the Bug Class
- Examples
- Receivers
- WS2IFSL
- NPFS
- Initiators
- NTOSKRNL NtSetInformationFile FileRenameInformation Class
- SMBv2 Server Driver
- Next Steps
- Conclusions

</details>

## Posts do Project Zero citados neste post

- [035 — Windows 10^H^H Symbolic Link Mitigations](../2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md)

---
[⬅ Voltar ao índice](../../README.md)
