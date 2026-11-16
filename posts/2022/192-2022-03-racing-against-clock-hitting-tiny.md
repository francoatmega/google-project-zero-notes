# Racing against the clock -- hitting a tiny kernel race window

> **Corrida contra o relógio: janelas de race minúsculas no kernel**

| Campo | Valor |
|---|---|
| Nº | 192 |
| Data | 2022-03-24 |
| Autor | Jann Horn |
| Tamanho | ~6560 palavras (~29 min de leitura) |
| Tags | `Linux kernel`, `race condition`, `timers` |
| Link | https://projectzero.google/2022/03/racing-against-clock-hitting-tiny.html |

## Resumo

Jann Horn alarga janela de race no kernel usando misses de cache, interrupções de timer e listas grandes para atingir confiabilidade, medindo resultados.

## Tópicos para estudar

- [ ] Técnicas para widening de race windows
- [ ] Timers e interrupções
- [ ] Medição estatística

<details><summary>Seções do post original</summary>

- Introduction
- The bug
- The race
- Missing some cache
- An interruption
- Setting an alarm
- [Sidenote] Absolute timers: Not quite absolute
- A really big list of things to do
- Measuring race outcomes
- Results: Debian kernel, on Tiger Lake
- Results: Other kernel, on Skylake
- How important is the cache miss?
- But wait, those graphs make no sense!
- (No) surprise: clock speed matters
- Causing a UAF
- Conclusion(s)
- Appendix: How impatient are interrupts?

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)
- [Eviction set](https://www.cs.columbia.edu/~simha/spyjs.ccs15.pdf)
- [Intel SDM, Volume 3A](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-software-developer-vol-3a-part-1-manual.pdf#page=378)

**Blog post / Write-up**

- [Anders Fogh's blogpost](https://dreamsofastone.blogspot.com/2016/02/row-hammer-java-script-and-mesi.html)
- [Gamozo Labs' Sushi Roll](https://gamozolabs.github.io/metrology/2019/08/19/sushi_roll.html)


---
[⬅ Voltar ao índice](../../README.md)
