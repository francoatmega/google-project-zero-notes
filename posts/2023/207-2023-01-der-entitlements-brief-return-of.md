# DER Entitlements: The (Brief) Return of the Psychic Paper

> **DER Entitlements: o breve retorno do Psychic Paper**

| Campo | Valor |
|---|---|
| Nº | 207 |
| Data | 2023-01-12 |
| Autor | Ivan Fratric |
| Tamanho | ~4563 palavras (~20 min de leitura) |
| Tags | `iOS`, `macOS`, `entitlements`, `parsing` |
| Link | https://projectzero.google/2023/01/der-entitlements-brief-return-of.html |

## Resumo

Bug no parsing de entitlements DER (libCoreEntitlements) que permitia ter entitlements diferentes para diferentes verificadores.

## Tópicos para estudar

- [ ] Entitlements e code signing
- [ ] Parser differentials
- [ ] DER encoding

<details><summary>Seções do post original</summary>

- DER Entitlements
- How entitlements are checked
- libCoreEntitlements
- Interlude: SHA1 Collisions
- The actual bug
- Exploitation
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [X.690 standard](https://www.itu.int/ITU-T/studygroups/com17/languages/X.690-0207.pdf)
- [SHA-1 is a Shambles](https://eprint.iacr.org/2020/014.pdf)

**Talk / Slides / Vídeo**

- [Here](https://www.blackhat.com/us-22/briefings/schedule/index.html#xmpp-stanza-smuggling-or-how-i-hacked-zoom-26618)
- [here (YouTube)](https://www.youtube.com/watch?v=ERaRNsvCBrw)

**Blog post / Write-up**

- [Psychic Paper](https://blog.siguza.net/psychicpaper/)


---
[⬅ Voltar ao índice](../../README.md)
