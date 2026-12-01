# 101 · Searching statically-linked vulnerable library functions in executable code

> **Buscando funções de bibliotecas estaticamente linkadas em binários**

🇺🇸 [Read in English](101-2018-12-searching-statically-linked-vulnerable.md)

| | |
|---|---|
| **Data** | 2018-12-18 |
| **Autor** | Thomas Dullien |
| **Tempo de leitura** | ~31 min (7220 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Bibliotecas, compiladores e ferramentas de IA](../../TOPICS.pt-BR.md#components-toolchain) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `functionsimsearch`, `simhash`, `binary-similarity`, `machine-learning` |
| **Post original** | https://projectzero.google/2018/12/searching-statically-linked-vulnerable.html |

## Resumo

Thomas Dullien apresenta FunctionSimSearch, biblioteca para achar cópias de funções vulneráveis de libs open-source em executáveis, usando SimHash aprendido e busca aproximada de vizinhos.

## Checklist de estudo

- [ ] Fuzzy matching de funções binárias
- [ ] SimHash e locality-sensitive hashing
- [ ] Aprender hashes a partir de exemplos (ML)
- [ ] Supply chain e "0ld days"

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/functionsimsearch](https://github.com/googleprojectzero/functionsimsearch) — Busca de similaridade de funções binárias com SimHash (arquivado).

<details><summary>Seções do post original</summary>

- Executive summary
- Technical blog post
- The need for good fuzzy matching
- Understanding the SimHash algorithm and what it provides
- A simple approximate nearest-neighbor search for hashes
- Choosing random bits as locality-sensitive hashes
- Choice of data structures
- Learning a SimHash from examples
- Using the cheap gradient principle
- Choosing a loss function for the SimHash distance
- Generating training data
- Real-world problems: Symbols
- Real-world problems: Reliably generating CFGs, and polluted data sets
- Data generation in practice
- Two ways of splitting the training / validation data
- Running the actual training process
- Understanding the results of training
- Using t-SNE as visualisation
- Examining TPR, FPR, IRR, and the ROC-curve
- Does this generalize to out-of-sample functions?
- Practical searching
- Using FunctionSimSearch from any Python-enabled RE tool
- Searching for unrar code in mpengine.dll
- Searching for libtiff code in Adobe Reader
- Searching for libtiff code through all my Windows DLLs

</details>

## Referências externas citadas

**Paper / PDF**

- [Genius ccs16](http://www.cs.ucr.edu/~heng/pubs/genius-ccs16.pdf)
- [CCS ‘17](https://arxiv.org/pdf/1708.06525.pdf)
- [Triplet](https://arxiv.org/abs/1704.01719)

**Talk / slides / vídeo**

- [SSTIC ‘18](https://www.sstic.org/2018/presentation/yadiff/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/100-2018-12-adventures-in-video-conferencing-part-5.pt-BR.md) · [Próximo post →](../../posts/2018/102-2018-12-on-vbscript.pt-BR.md)
