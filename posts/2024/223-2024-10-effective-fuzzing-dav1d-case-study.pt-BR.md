# 223 · Effective Fuzzing: A Dav1d Case Study

> **Fuzzing efetivo: estudo de caso Dav1d**

🇺🇸 [Read in English](223-2024-10-effective-fuzzing-dav1d-case-study.md)

| | |
|---|---|
| **Data** | 2024-10-03 |
| **Autor** | Nick Galloway |
| **Tempo de leitura** | ~8 min (1770 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `dav1d`, `av1`, `oss-fuzz`, `fuzzing-space` |
| **CVEs** | [CVE-2024-1580](https://www.cve.org/CVERecord?id=CVE-2024-1580) |
| **Post original** | https://projectzero.google/2024/10/effective-fuzzing-dav1d-case-study.html |

## Resumo

Integer overflow no decodificador AV1 dav1d (CVE-2024-1580) que o OSS-Fuzz não achou; explica a definição do espaço de fuzzing e o fuzzer modificado.

## Checklist de estudo

- [ ] Limitações de fuzzers existentes
- [ ] Definição do espaço de entradas
- [ ] Integer overflow → OOB write

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

<details><summary>Seções do post original</summary>

- Background
- Dav1d
- The integer overflow
- Fuzzing Space Definition
- Modified Dav1d Fuzzer
- Conclusion
- P.S.: OSS-Fuzz Bughunters Reward Program

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md) · [Próximo post →](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md)
