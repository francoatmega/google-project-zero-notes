# The Definitive Guide on Win32 to NT Path Conversion

> **Guia definitivo de conversão de paths Win32 → NT**

| Campo | Valor |
|---|---|
| Nº | 047 |
| Data | 2016-02-29 |
| Autor | James Forshaw |
| Tamanho | ~4855 palavras (~21 min de leitura) |
| Tags | `Windows`, `paths`, `file system`, `bug class` |
| Link | https://projectzero.google/2016/02/the-definitive-guide-on-win32-to-nt.html |

## Resumo

Forshaw cataloga todos os tipos de path DOS/Win32 (drive absolute/relative, rooted, UNC, local device, root local device) e como são convertidos para paths NT, com as peculiaridades que geram vulnerabilidades.

## Tópicos para estudar

- [ ] Tipos de paths DOS e regras de conversão
- [ ] Prefixos \\?\ e \\.\ e \??\
- [ ] Normalização, trailing dots/espaços
- [ ] Bugs de validação de path em aplicações

<details><summary>Seções do post original</summary>

- Posted by James Forshaw, path’ological reverse engineer.
- Background on the Relationship Between Win32 and NT Paths
- Types of DOS Path
- Drive Absolute
- Drive Relative
- Rooted
- Relative
- UNC Absolute
- Local Device
- Root Local Device
- Bypassing Device and UNC Path Checks
- Conclusions
- Example Program

</details>

---
[⬅ Voltar ao índice](../../README.md)
