# A 0-click exploit chain for the Pixel 9 Part 1: Decoding Dolby

> **Cadeia 0-click no Pixel 9, parte 1: Dolby**

| Campo | Valor |
|---|---|
| Nº | 245 |
| Data | 2026-01-14 |
| Autor | Natalie Silvanovich |
| Tamanho | ~10673 palavras (~46 min de leitura) |
| Tags | `Android`, `Pixel`, `Dolby`, `0-click` |
| Link | https://projectzero.google/2026/01/pixel-0-click-part-1.html |

## Resumo

Transcrição automática de áudio torna o Dolby Unified Decoder superfície 0-click; Natalie explora bug (CVE-2025-54957) até controlar PC no mediacodec.

## Tópicos para estudar

- [ ] Superfície 0-click por recursos de IA
- [ ] Dolby UDC / E-AC-3
- [ ] Write-what-where e controle de PC

<details><summary>Seções do post original</summary>

- The Dolby Unified Decoder
- The Bug
- Decoder Memory Layout
- Write what where?
- Extending the evo heap
- Controlling PC
- Non-contiguous Overwrites
- Overwriting payload_extra
- Calling Controllable Functions
- What’s the plan, (Seth and) Jann?
- The Exploit
- longmem
- 1_adjust_write_heap
- 2_adjust_write_heap_special
- 3_adjust_write_heap
- 4_adjust_write_heap_special
- 5_do_heap_write
- 6_write_pc
- 7_garbage
- 8_write_str_str
- 10_write_x0
- 12_write_x1
- 14_write_fopen
- 16_garbage to 23_garbage
- 24_write_str_str

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Ts 102366v010401p](https://www.etsi.org/deliver/etsi_ts/102300_102399/102366/01.04.01_60/ts_102366v010401p.pdf)


## Posts do Project Zero citados neste post

- [246 — A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave](246-2026-01-pixel-0-click-part-2.md)

---
[⬅ Voltar ao índice](../../README.md)
