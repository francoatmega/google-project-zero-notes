# Trashing the Flow of Data

> **Trashing the Flow of Data (TurboFan)**

| Campo | Valor |
|---|---|
| Nº | 112 |
| Data | 2019-05-10 |
| Autor | Stephen Röttger |
| Tamanho | ~2319 palavras (~10 min de leitura) |
| Tags | `Chrome`, `V8`, `JIT`, `TurboFan` |
| Link | https://projectzero.google/2019/05/trashing-flow-of-data.html |

## Resumo

Bug no compilador TurboFan do V8 (crbug 944062) achado por fuzzing (fuzzilli) e auditoria; explica o erro de análise de fluxo e como obter leak e escrita arbitrária.

## Tópicos para estudar

- [ ] Compiladores JIT e otimizações
- [ ] Bugs de tipagem/análise no TurboFan
- [ ] addrof/fakeobj e escrita arbitrária

<details><summary>Seções do post original</summary>

- The Vulnerability
- Information Leak
- Arbitrary Write
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [v8.dev/blog/trash-talk](https://v8.dev/blog/trash-talk)

**Blog post / Write-up**

- [Elements kinds](https://v8.dev/blog/elements-kinds)
- [Exploiting math expm1 v8](https://abiondo.me/2019/01/02/exploiting-math-expm1-v8/#javascript-exploitation-primitives)


---
[⬅ Voltar ao índice](../../README.md)
