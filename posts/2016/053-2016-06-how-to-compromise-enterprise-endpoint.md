# How to Compromise the Enterprise Endpoint

> **Como comprometer o endpoint corporativo (Symantec)**

| Campo | Valor |
|---|---|
| Nº | 053 |
| Data | 2016-06-28 |
| Autor | Tavis Ormandy |
| Tamanho | ~1622 palavras (~7 min de leitura) |
| Tags | `antivirus`, `Symantec`, `RCE`, `wormable` |
| Link | https://projectzero.google/2016/06/how-to-compromise-enterprise-endpoint.html |

## Resumo

Tavis publica várias RCEs "wormable" no motor da Symantec/Norton, incluindo unpacker rodando no kernel e stack overflow em parsing de PowerPoint, exploráveis só enviando um arquivo.

## Tópicos para estudar

- [ ] Unpackers rodando com privilégio de kernel
- [ ] Stack buffer overflow em parsers de formatos
- [ ] Heurísticas (BloodHound) como superfície
- [ ] Vetores sem interação (email, download)

<details><summary>Seções do post original</summary>

- Posted by Tavis Ormandy.
- CVE-2016-2208: Vulnerability Details
- PowerPoint Stream Stack Buffer Overflow
- BloodHound Heuristics
- Exploitation
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Here](https://www.symantec.com/avcenter/reference/heuristc.pdf)


## Posts do Project Zero citados neste post

- [023 — Analysis and Exploitation of an ESET Vulnerability](../2015/023-2015-06-analysis-and-exploitation-of-eset.md)
- [038 — Kaspersky: Mo Unpackers, Mo Problems.](../2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.md)
- [044 — FireEye Exploitation: Project Zero’s Vulnerability of the Beast](../2015/044-2015-12-fireeye-exploitation-project-zeros.md)

---
[⬅ Voltar ao índice](../../README.md)
