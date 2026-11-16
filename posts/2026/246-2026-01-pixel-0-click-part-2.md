# A 0-click exploit chain for the Pixel 9 Part 2: Cracking the Sandbox with a Big Wave

> **Cadeia 0-click no Pixel 9, parte 2: BigWave**

| Campo | Valor |
|---|---|
| Nº | 246 |
| Data | 2026-01-14 |
| Autor | Seth Jenkins |
| Tamanho | ~2399 palavras (~10 min de leitura) |
| Tags | `Android`, `Pixel`, `kernel driver`, `sandbox` |
| Link | https://projectzero.google/2026/01/pixel-0-click-part-2.html |

## Resumo

A partir do contexto mediacodec, Seth Jenkins acha bug no driver /dev/bigwave, usa o truque de KASLR sem leak e obtém R/W de kernel para completar a cadeia.

## Tópicos para estudar

- [ ] DriverCartographer e enumeração de drivers
- [ ] Bug no BigWave
- [ ] Integração das etapas

<details><summary>Seções do post original</summary>

- The (Very Short) Bug Hunt
- The Nicest Bug
- Defeating KASLR (by doing nothing at all)
- Creating an arbitrary read/write
- Integrating into the Dolby exploit
- Finalizing the exploit

</details>

## Posts do Project Zero citados neste post

- [215 — Analyzing a Modern In-the-wild Android Exploit](../2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md)
- [220 — Driving forward in Android drivers](../2024/220-2024-06-driving-forward-in-android-drivers.md)
- [228 — The Qualcomm DSP Driver - Unexpectedly Excavating an Exploit](../2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.md)
- [240 — Defeating KASLR by Doing Nothing at All](../2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.md)
- [247 — A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?](247-2026-01-pixel-0-click-part-3.md)

---
[⬅ Voltar ao índice](../../README.md)
