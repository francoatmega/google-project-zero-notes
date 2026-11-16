# Searching statically-linked vulnerable library functions in executable code

> **Buscando funções de bibliotecas estaticamente linkadas em binários**

| Campo | Valor |
|---|---|
| Nº | 101 |
| Data | 2018-12-18 |
| Autor | Thomas Dullien |
| Tamanho | ~16438 palavras (~71 min de leitura) |
| Tags | `binary similarity`, `SimHash`, `ML`, `ferramenta` |
| Link | https://projectzero.google/2018/12/searching-statically-linked-vulnerable.html |

## Resumo

Thomas Dullien apresenta FunctionSimSearch, biblioteca para achar cópias de funções vulneráveis de libs open-source em executáveis, usando SimHash aprendido e busca aproximada de vizinhos.

## Tópicos para estudar

- [ ] Fuzzy matching de funções binárias
- [ ] SimHash e locality-sensitive hashing
- [ ] Aprender hashes a partir de exemplos (ML)
- [ ] Supply chain e "0ld days"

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Genius ccs16](http://www.cs.ucr.edu/~heng/pubs/genius-ccs16.pdf)
- [CCS ‘17](https://arxiv.org/pdf/1708.06525.pdf)
- [Triplet](https://arxiv.org/abs/1704.01719)

**Talk / Slides / Vídeo**

- [SSTIC ‘18](https://www.sstic.org/2018/presentation/yadiff/)


---
[⬅ Voltar ao índice](../../README.md)
