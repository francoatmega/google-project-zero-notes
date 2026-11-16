# This shouldn't have happened: A vulnerability postmortem

> **This shouldn't have happened: postmortem de vulnerabilidade (NSS)**

| Campo | Valor |
|---|---|
| Nº | 188 |
| Data | 2021-12-01 |
| Autor | Tavis Ormandy |
| Tamanho | ~2099 palavras (~9 min de leitura) |
| Tags | `NSS`, `fuzzing`, `postmortem` |
| Link | https://projectzero.google/2021/12/this-shouldnt-have-happened.html |

## Resumo

Tavis encontra overflow trivial em verificação de assinatura no NSS e analisa por que fuzzing e revisão não o encontraram: limites arbitrários, falta de testes end-to-end.

## Tópicos para estudar

- [ ] Lacunas de fuzzing
- [ ] Limites arbitrários de tamanho
- [ ] Lições de engenharia

<details><summary>Seções do post original</summary>

- Introduction
- Analysis
- How did I find the bug?
- Stack Coverage
- Object Isolation
- Do these approaches work?
- Lessons Learned
- What went wrong
- Issue #1 Missing end-to-end testing.
- Issue #2 Arbitrary size limits.
- Issue #3 Misleading metrics.
- What Worked
- Recommendations
- Short Term
- Solution
- Credits

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Memory safety](https://research.mozilla.org/rust/)
- [Nss fuzzing corpus](https://github.com/mozilla/nss-fuzzing-corpus)


---
[⬅ Voltar ao índice](../../README.md)
