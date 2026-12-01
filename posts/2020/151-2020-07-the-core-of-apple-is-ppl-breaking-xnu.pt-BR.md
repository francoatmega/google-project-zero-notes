# 151 · The core of Apple is PPL: Breaking the XNU kernel's kernel

> **The core of Apple is PPL**

🇺🇸 [Read in English](151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.md)

| | |
|---|---|
| **Data** | 2020-07-31 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~5 min (1232 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `ppl`, `page-protection-layer`, `physical-mapping` |
| **Post original** | https://projectzero.google/2020/07/the-core-of-apple-is-ppl-breaking-xnu.html |

## Resumo

Ideias para burlar o Page Protection Layer usando só primitiva de mapeamento físico, mais um bug encontrado no PPL.

## Checklist de estudo

- [ ] Page Protection Layer
- [ ] Privilégio acima do kernel

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 103 Problema de TLB em mremap() do Linux](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.pt-BR.md "Problema de TLB em mremap() do Linux")
- [🔴 137 Mitigações também são superfície de ataque](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.pt-BR.md "Mitigações também são superfície de ataque")
- [🔴 150 One Byte to rule them all (iOS)](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md "One Byte to rule them all (iOS)")

## Leia depois (posts posteriores que citam este)

- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")
- [🔴 185 Como um bug simples de memory corruption no Linux leva ao comprometimento total](../../posts/2021/185-2021-10-how-simple-linux-kernel-memory.pt-BR.md "Como um bug simples de memory corruption no Linux leva ao comprometimento total")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md) · [Próximo post →](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.pt-BR.md)
