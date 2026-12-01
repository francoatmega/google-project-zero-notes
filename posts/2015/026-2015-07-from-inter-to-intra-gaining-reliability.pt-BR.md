# 026 · From inter to intra: gaining reliability

> **From inter to intra: ganhando confiabilidade (parte 2/4)**

🇺🇸 [Read in English](026-2015-07-from-inter-to-intra-gaining-reliability.md)

| | |
|---|---|
| **Data** | 2015-07-10 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~4 min (850 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Confiabilidade de exploits](../../TOPICS.pt-BR.md#techniques-exploit-reliability) |
| **Palavras-chave** | `flash`, `shaders`, `intra-chunk` |
| **Post original** | https://projectzero.google/2015/07/from-inter-to-intra-gaining-reliability_10.html |

## Resumo

Continuação: reexamina a primitiva do bug 324 do Flash e mostra como transformar a corrupção inter-chunk em intra-chunk, obtendo um exploit determinístico.

## Checklist de estudo

- [ ] Corrupção intra-objeto vs. inter-objeto
- [ ] Eliminando dependência do layout do heap
- [ ] Shaders do Flash como superfície

## Leia antes

- [🟡 024 O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md "O que é uma 'boa' vulnerabilidade de memory corruption? (parte 1/4)")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/025-2015-07-when-int-is-new-short.pt-BR.md) · [Próximo post →](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.pt-BR.md)
