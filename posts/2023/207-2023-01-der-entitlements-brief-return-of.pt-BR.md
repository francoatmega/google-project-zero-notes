# 207 · DER Entitlements: The (Brief) Return of the Psychic Paper

> **DER Entitlements: o breve retorno do Psychic Paper**

🇺🇸 [Read in English](207-2023-01-der-entitlements-brief-return-of.md)

| | |
|---|---|
| **Data** | 2023-01-12 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~19 min (4481 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios), [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Parser differentials](../../TOPICS.pt-BR.md#techniques-parser-differential) |
| **Palavras-chave** | `entitlements`, `der`, `code-signing`, `psychic-paper` |
| **CVEs** | [CVE-2022-42855](https://www.cve.org/CVERecord?id=CVE-2022-42855) |
| **Post original** | https://projectzero.google/2023/01/der-entitlements-brief-return-of.html |

## Resumo

Bug no parsing de entitlements DER (libCoreEntitlements) que permitia ter entitlements diferentes para diferentes verificadores.

## Checklist de estudo

- [ ] Entitlements e code signing
- [ ] Parser differentials
- [ ] DER encoding

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

<details><summary>Seções do post original</summary>

- DER Entitlements
- How entitlements are checked
- libCoreEntitlements
- Interlude: SHA1 Collisions
- The actual bug
- Exploitation
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [X.690 standard](https://www.itu.int/ITU-T/studygroups/com17/languages/X.690-0207.pdf)
- [SHA-1 is a Shambles](https://eprint.iacr.org/2020/014.pdf)

**Talk / slides / vídeo**

- [Here](https://www.blackhat.com/us-22/briefings/schedule/index.html#xmpp-stanza-smuggling-or-how-i-hacked-zoom-26618)
- [here (YouTube)](https://www.youtube.com/watch?v=ERaRNsvCBrw)

**Blog post / write-up**

- [Psychic Paper](https://blog.siguza.net/psychicpaper/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.pt-BR.md) · [Próximo post →](../../posts/2023/208-2023-01-exploiting-null-dereferences-in-linux.pt-BR.md)
