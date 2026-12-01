# 245 · A 0-click exploit chain for the Pixel 9 Part 1: Decoding Dolby

> **Cadeia 0-click no Pixel 9, parte 1: Dolby**

🇺🇸 [Read in English](245-2026-01-pixel-0-click-part-1.md)

| | |
|---|---|
| **Data** | 2026-01-14 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~46 min (10673 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow) |
| **Técnicas** | [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop) |
| **Palavras-chave** | `pixel-9`, `dolby`, `udc`, `e-ac-3`, `mediacodec`, `audio-transcription` |
| **CVEs** | [CVE-2025-36934](https://www.cve.org/CVERecord?id=CVE-2025-36934), [CVE-2025-49415](https://www.cve.org/CVERecord?id=CVE-2025-49415), [CVE-2025-54957](https://www.cve.org/CVERecord?id=CVE-2025-54957) |
| **Série** | [Cadeia 0-click para o Pixel 9/10](../../README.pt-BR.md#series-pixel-0-click) — parte 1 de 4 · [próxima parte](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2026/01/pixel-0-click-part-1.html |

## Resumo

Transcrição automática de áudio torna o Dolby Unified Decoder superfície 0-click; Natalie explora bug (CVE-2025-54957) até controlar PC no mediacodec.

## Checklist de estudo

- [ ] Superfície 0-click por recursos de IA
- [ ] Dolby UDC / E-AC-3
- [ ] Write-what-where e controle de PC

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 253 Cadeia 0-click no Pixel 10](../../posts/2026/253-2026-05-pixel-10-exploit.pt-BR.md "Cadeia 0-click no Pixel 10")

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

## Referências externas citadas

**Paper / PDF**

- [Ts 102366v010401p](https://www.etsi.org/deliver/etsi_ts/102300_102399/102366/01.04.01_60/ts_102366v010401p.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/244-2025-12-windows-exploitation-techniques.pt-BR.md) · [Próximo post →](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md)
