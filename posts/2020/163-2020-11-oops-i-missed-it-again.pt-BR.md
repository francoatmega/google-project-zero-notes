# 163 · Oops, I missed it again!

> **Oops, I missed it again!**

🇺🇸 [Read in English](163-2020-11-oops-i-missed-it-again.md)

| | |
|---|---|
| **Data** | 2020-11-13 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~9 min (1960 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis), [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `xnu`, `copy-paste-bugs`, `methodology` |
| **Post original** | https://projectzero.google/2020/11/oops-i-missed-it-again.html |

## Resumo

Relato curto de Brandon Azad sobre não perceber um bug que estava à vista até ver o patch, discutindo copypasta e análise de código XNU.

## Checklist de estudo

- [ ] Viés na auditoria de código
- [ ] Copy-paste bugs
- [ ] Aprender com patches

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>

## Leia antes

- [🔴 069 Exploração orientada a exceções no iOS](../../posts/2017/069-2017-04-exception-oriented-exploitation-on-ios.pt-BR.md "Exploração orientada a exceções no iOS")
- [🔴 150 One Byte to rule them all (iOS)](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md "One Byte to rule them all (iOS)")

<details><summary>Seções do post original</summary>

- Some suspicious code
- Once more, with symbols
- Another recipe for copypasta
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/162-2020-10-enter-the-vault-auth-issues-hashicorp-vault.pt-BR.md) · [Próximo post →](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md)
