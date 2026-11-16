# Fuzzing Closed-Source JavaScript Engines with Coverage Feedback

> **Fuzzing de engines JS fechados com feedback de cobertura**

| Campo | Valor |
|---|---|
| Nº | 184 |
| Data | 2021-09-14 |
| Autor | Ivan Fratric |
| Tamanho | ~3003 palavras (~13 min de leitura) |
| Tags | `fuzzing`, `JavaScript`, `TinyInst`, `Fuzzilli` |
| Link | https://projectzero.google/2021/09/fuzzing-closed-source-javascript.html |

## Resumo

Ivan Fratric combina Fuzzilli + TinyInst e fuzzing por gramática com cobertura para fuzzar engines fechados (jscript9), com resultados.

## Tópicos para estudar

- [ ] Instrumentação binária (TinyInst)
- [ ] Fuzzilli com alvos closed-source
- [ ] Grammar-based mutation

<details><summary>Seções do post original</summary>

- Introduction or “when you can’t beat them, join them”
- Approach 1: Fuzzilli + TinyInst
- Approach 2: Grammar-based mutation fuzzing with Jackalope
- Results
- Limitations and improvement ideas
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [OffensiveCon talk](https://www.youtube.com/watch?v=OHjq9Y66yfc)

**Blog post / Write-up**

- [The future of internet explorer on windows 10 is in microsoft edge](https://blogs.windows.com/windowsexperience/2021/05/19/the-future-of-internet-explorer-on-windows-10-is-in-microsoft-edge/)
- [Swift cmake examples](https://github.com/compnerd/swift-cmake-examples)


---
[⬅ Voltar ao índice](../../README.md)
