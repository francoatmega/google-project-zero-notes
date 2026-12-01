# 075 · The Great DOM Fuzz-off of 2017

> **The Great DOM Fuzz-off of 2017**

🇺🇸 [Read in English](075-2017-09-the-great-dom-fuzz-off-of-2017.md)

| | |
|---|---|
| **Data** | 2017-09-21 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~9 min (2166 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `domato`, `dom`, `grammar-fuzzing`, `coverage` |
| **CVEs** | [CVE-2016-9079](https://www.cve.org/CVERecord?id=CVE-2016-9079) |
| **Post original** | https://projectzero.google/2017/09/the-great-dom-fuzz-off-of-2017.html |

## Resumo

Ivan Fratric fuzza os engines DOM dos principais browsers com o Domato (gramáticas) e compara resultados; também testa fuzzing guiado por cobertura.

## Checklist de estudo

- [ ] Fuzzing baseado em gramáticas (Domato)
- [ ] Bugs de DOM (UAF)
- [ ] Comparação entre browsers
- [ ] Coverage-guided vs. generativo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/domato](https://github.com/googleprojectzero/domato) — Fuzzer de DOM baseado em gramáticas, também usado para VBScript e outras linguagens.

## Leia depois (posts posteriores que citam este)

- [🟡 085 Drawing Outside the Box: precisão em bibliotecas gráficas](../../posts/2018/085-2018-07-drawing-outside-box-precision-issues-in.pt-BR.md "Drawing Outside the Box: precisão em bibliotecas gráficas")
- [🔴 091 365 dias depois: bugs no Safari com ferramentas públicas](../../posts/2018/091-2018-10-365-days-later-finding-and-exploiting.pt-BR.md "365 dias depois: bugs no Safari com ferramentas públicas")

<details><summary>Seções do post original</summary>

- Introduction
- The fuzzer
- Setup
- Results
- Experimenting with coverage-guided DOM fuzzing
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/074-2017-08-bypassing-virtualbox-process-hardening.pt-BR.md) · [Próximo post →](../../posts/2017/076-2017-09-over-air-vol-2-pt-1-exploiting-wi-fi.pt-BR.md)
