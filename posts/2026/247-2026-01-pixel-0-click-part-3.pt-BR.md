# 247 · A 0-click exploit chain for the Pixel 9 Part 3: Where do we go from here?

> **Cadeia 0-click no Pixel 9, parte 3: e agora?**

🇺🇸 [Read in English](247-2026-01-pixel-0-click-part-3.md)

| | |
|---|---|
| **Data** | 2026-01-14 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~11 min (2523 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Técnicas** | [Patch gap](../../TOPICS.pt-BR.md#techniques-patch-gap) |
| **Palavras-chave** | `pixel-9`, `ecosystem`, `patch-propagation` |
| **CVEs** | [CVE-2025-36934](https://www.cve.org/CVERecord?id=CVE-2025-36934), [CVE-2025-54957](https://www.cve.org/CVERecord?id=CVE-2025-54957) |
| **Série** | [Cadeia 0-click para o Pixel 9/10](../../README.pt-BR.md#series-pixel-0-click) — parte 3 de 4 · ← [parte anterior](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md) · [próxima parte](../../posts/2026/253-2026-05-pixel-10-exploit.pt-BR.md) → |
| **Post original** | https://projectzero.google/2026/01/pixel-0-click-part-3.html |

## Resumo

Problemas no ecossistema: superfície de áudio, tempo de descoberta, facilidade de exploração e propagação de patches; recomendações.

## Checklist de estudo

- [ ] Patch propagation
- [ ] Recomendações para Android

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [like-dbg](https://github.com/0xricksanchez/like-dbg) — Framework em Docker para compilar qualquer versão do kernel Linux e depurá-la no QEMU com GDB — ideal para reproduzir bugs. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🔴 246 Cadeia 0-click no Pixel 9, parte 2: BigWave](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md "Cadeia 0-click no Pixel 9, parte 2: BigWave")
- [🔴 215 Analisando um exploit Android ITW moderno](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.pt-BR.md "Analisando um exploit Android ITW moderno")
- [🟢 217 Primeiro celular com MTE no mercado (Pixel 8)](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.pt-BR.md "Primeiro celular com MTE no mercado (Pixel 8)")
- [🔴 220 Avançando em drivers Android](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.pt-BR.md "Avançando em drivers Android")
- [🔴 228 Driver DSP da Qualcomm: escavando um exploit](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.pt-BR.md "Driver DSP da Qualcomm: escavando um exploit")
- [🟡 240 Derrotando KASLR sem fazer nada](../../posts/2025/240-2025-11-defeating-kaslr-by-doing-nothing-at-all.pt-BR.md "Derrotando KASLR sem fazer nada")

<details><summary>Seções do post original</summary>

- Audio Attack Surface
- Bug Discovery Time Frames
- Ease of Exploitability
- Patch Timeframe
- Patch Propagation
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Dolby security advisory CVE 2025 54957 Oct 14 25](https://professional.dolby.com/siteassets/pdfs/dolby-security-advisory-CVE-2025-54957-Oct-14-25.pdf)

**Blog post / write-up**

- [Vulnerability disclosure policy](https://googleprojectzero.blogspot.com/p/vulnerability-disclosure-policy.html)
- [Queue hardening enhancements](https://android-developers.googleblog.com/2019/05/queue-hardening-enhancements.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/246-2026-01-pixel-0-click-part-2.pt-BR.md) · [Próximo post →](../../posts/2026/248-2026-01-windows-administrator-protection.pt-BR.md)
