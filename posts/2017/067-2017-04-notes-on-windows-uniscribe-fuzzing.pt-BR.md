# 067 · Notes on Windows Uniscribe Fuzzing

> **Notas sobre fuzzing do Uniscribe**

🇺🇸 [Read in English](067-2017-04-notes-on-windows-uniscribe-fuzzing.md)

| | |
|---|---|
| **Data** | 2017-04-10 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~12 min (2681 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Fontes](../../TOPICS.pt-BR.md#components-fonts) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `uniscribe`, `text-shaping`, `pageheap` |
| **CVEs** | [CVE-2016-7274](https://www.cve.org/CVERecord?id=CVE-2016-7274), [CVE-2017-0084](https://www.cve.org/CVERecord?id=CVE-2017-0084), [CVE-2017-0086](https://www.cve.org/CVERecord?id=CVE-2017-0086), [CVE-2017-0087](https://www.cve.org/CVERecord?id=CVE-2017-0087), [CVE-2017-0088](https://www.cve.org/CVERecord?id=CVE-2017-0088), [CVE-2017-0089](https://www.cve.org/CVERecord?id=CVE-2017-0089), [CVE-2017-0090](https://www.cve.org/CVERecord?id=CVE-2017-0090), [CVE-2017-0108](https://www.cve.org/CVERecord?id=CVE-2017-0108) |
| **Post original** | https://projectzero.google/2017/04/notes-on-windows-uniscribe-fuzzing.html |

## Resumo

29 bugs em código de fontes do Uniscribe; diferencial foi a abordagem de fuzzing com corpus, configuração de mutação e detecção de crashes em user-mode.

## Checklist de estudo

- [ ] Uniscribe e shaping de texto
- [ ] Corpus, mutação e detecção de crashes (PageHeap)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>
- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")
- [🟡 036 QR codes no IE: memory disclosure cross-platform via fontes](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.pt-BR.md "QR codes no IE: memory disclosure cross-platform via fontes")
- [🟢 052 Um ano de fuzzing de fontes no kernel Windows #1 - resultados](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md "Um ano de fuzzing de fontes no kernel Windows #1 - resultados")
- [🟡 054 Um ano de fuzzing de fontes #2 - técnicas](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md "Um ano de fuzzing de fontes #2 - técnicas")

<details><summary>Seções do post original</summary>

- Introduction
- Results at a glance
- Input corpus, mutation configuration and adjusting the test harness
- Crash detection
- Conclusions
- References

</details>

## Referências externas citadas

**Blog post / write-up**

- [Microsoft windows loaduvstable heap based buffer overflow vulnerability](http://blogs.flexerasoftware.com/secunia-research/2016/12/microsoft_windows_loaduvstable_heap_based_buffer_overflow_vulnerability.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/066-2017-04-pandavirtualization-exploiting-xen.pt-BR.md) · [Próximo post →](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.pt-BR.md)
