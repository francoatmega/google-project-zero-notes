# Effective Fuzzing: A Dav1d Case Study

> **Fuzzing efetivo: estudo de caso Dav1d**

| Campo | Valor |
|---|---|
| Nº | 223 |
| Data | 2024-10-03 |
| Autor | Nick Galloway |
| Tamanho | ~1807 palavras (~8 min de leitura) |
| Tags | `fuzzing`, `AV1`, `OSS-Fuzz` |
| Link | https://projectzero.google/2024/10/effective-fuzzing-dav1d-case-study.html |

## Resumo

Integer overflow no decodificador AV1 dav1d (CVE-2024-1580) que o OSS-Fuzz não achou; explica a definição do espaço de fuzzing e o fuzzer modificado.

## Tópicos para estudar

- [ ] Limitações de fuzzers existentes
- [ ] Definição do espaço de entradas
- [ ] Integer overflow → OOB write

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
[⬅ Voltar ao índice](../../README.md)
