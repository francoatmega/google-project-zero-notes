# 101 · Searching statically-linked vulnerable library functions in executable code

🇧🇷 [Leia em português](101-2018-12-searching-statically-linked-vulnerable.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-12-18 |
| **Author** | Thomas Dullien |
| **Reading time** | ~31 min (7220 words) |
| **Type** | Fuzzing & tooling |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Libraries, compilers & AI tooling](../../TOPICS.md#components-toolchain) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `functionsimsearch`, `simhash`, `binary-similarity`, `machine-learning` |
| **Original post** | https://projectzero.google/2018/12/searching-statically-linked-vulnerable.html |

## Summary

Thomas Dullien presents FunctionSimSearch, a library to find copies of vulnerable open-source library functions in executables, using a learned SimHash and approximate nearest-neighbour search.

## Study checklist

- [ ] Fuzzy matching of binary functions
- [ ] SimHash and locality-sensitive hashing
- [ ] Learning hashes from examples (ML)
- [ ] Supply chain and "0ld days"

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

**Project Zero tools used in this post:**

- [googleprojectzero/functionsimsearch](https://github.com/googleprojectzero/functionsimsearch) — SimHash-based binary function similarity search (archived).

<details><summary>Sections of the original post</summary>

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

## External references cited

**Paper / PDF**

- [Genius ccs16](http://www.cs.ucr.edu/~heng/pubs/genius-ccs16.pdf)
- [CCS ‘17](https://arxiv.org/pdf/1708.06525.pdf)
- [Triplet](https://arxiv.org/abs/1704.01719)

**Talk / slides / video**

- [SSTIC ‘18](https://www.sstic.org/2018/presentation/yadiff/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2018/100-2018-12-adventures-in-video-conferencing-part-5.md) · [Next post →](../../posts/2018/102-2018-12-on-vbscript.md)
