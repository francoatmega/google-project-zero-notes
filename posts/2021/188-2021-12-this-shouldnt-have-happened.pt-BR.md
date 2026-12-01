# 188 · This shouldn't have happened: A vulnerability postmortem

> **This shouldn't have happened: postmortem de vulnerabilidade (NSS)**

🇺🇸 [Read in English](188-2021-12-this-shouldnt-have-happened.md)

| | |
|---|---|
| **Data** | 2021-12-01 |
| **Autor** | Tavis Ormandy |
| **Tempo de leitura** | ~8 min (1916 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Bibliotecas, compiladores e ferramentas de IA](../../TOPICS.pt-BR.md#components-toolchain) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `nss`, `signature-verification`, `postmortem` |
| **CVEs** | [CVE-2021-43527](https://www.cve.org/CVERecord?id=CVE-2021-43527) |
| **Post original** | https://projectzero.google/2021/12/this-shouldnt-have-happened.html |

## Resumo

Tavis encontra overflow trivial em verificação de assinatura no NSS e analisa por que fuzzing e revisão não o encontraram: limites arbitrários, falta de testes end-to-end.

## Checklist de estudo

- [ ] Lacunas de fuzzing
- [ ] Limites arbitrários de tamanho
- [ ] Lições de engenharia

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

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

## Referências externas citadas

**Blog post / write-up**

- [Memory safety](https://research.mozilla.org/rust/)
- [Nss fuzzing corpus](https://github.com/mozilla/nss-fuzzing-corpus)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/187-2021-10-windows-exploitation-tricks-relaying.pt-BR.md) · [Próximo post →](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md)
