# Notes on Windows Uniscribe Fuzzing

> **Notas sobre fuzzing do Uniscribe**

| Campo | Valor |
|---|---|
| Nº | 067 |
| Data | 2017-04-10 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~2681 palavras (~12 min de leitura) |
| Tags | `Windows`, `fonts`, `fuzzing` |
| Link | https://projectzero.google/2017/04/notes-on-windows-uniscribe-fuzzing.html |

## Resumo

29 bugs em código de fontes do Uniscribe; diferencial foi a abordagem de fuzzing com corpus, configuração de mutação e detecção de crashes em user-mode.

## Tópicos para estudar

- [ ] Uniscribe e shaping de texto
- [ ] Corpus, mutação e detecção de crashes (PageHeap)

<details><summary>Seções do post original</summary>

- Introduction
- Results at a glance
- Input corpus, mutation configuration and adjusting the test harness
- Crash detection
- Conclusions
- References

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Microsoft windows loaduvstable heap based buffer overflow vulnerability](http://blogs.flexerasoftware.com/secunia-research/2016/12/microsoft_windows_loaduvstable_heap_based_buffer_overflow_vulnerability.html)


## Posts do Project Zero citados neste post

- [029 — One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md)
- [036 — Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure](../2015/036-2015-09-enabling-qr-codes-in-internet-explorer.md)
- [052 — A year of Windows kernel font fuzzing #1: the results](../2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md)
- [054 — A year of Windows kernel font fuzzing #2: the techniques](../2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md)

---
[⬅ Voltar ao índice](../../README.md)
