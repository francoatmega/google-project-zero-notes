# 217 · First handset with MTE on the market

> **Primeiro celular com MTE no mercado (Pixel 8)**

🇺🇸 [Read in English](217-2023-11-first-handset-with-mte-on-market.md)

| | |
|---|---|
| **Data** | 2023-11-03 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~8 min (1757 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Memory tagging (MTE)](../../TOPICS.pt-BR.md#techniques-mte) |
| **Palavras-chave** | `pixel-8`, `arm`, `chrome` |
| **Série** | [MTE As Implemented](../../README.pt-BR.md#series-mte-as-implemented) — parte 5 de 5 · ← [parte anterior](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md) |
| **Post original** | https://projectzero.google/2023/11/first-handset-with-mte-on-market.html |

## Resumo

Com o Pixel 8, o MTE fica disponível em produção; Mark Brand mostra como habilitar MTE no sistema e no Chrome e os resultados de uso diário.

## Checklist de estudo

- [ ] Habilitar MTE em Android
- [ ] MTE no Chrome
- [ ] Bugs encontrados no uso

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟢 214 Resumo: MTE na prática](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md "Resumo: MTE na prática")
- [🔴 212 MTE na prática, parte 2: estudos de caso de mitigação](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md "MTE na prática, parte 2: estudos de caso de mitigação")

## Leia depois (posts posteriores que citam este)

- [🟢 247 Cadeia 0-click no Pixel 9, parte 3: e agora?](../../posts/2026/247-2026-01-pixel-0-click-part-3.pt-BR.md "Cadeia 0-click no Pixel 9, parte 3: e agora?")

<details><summary>Seções do post original</summary>

- Introduction
- Disclaimer
- 1 On a team member's device, a single MTE detection of a use-after-free bug happened last week. This resulted in a crash that wasn't noticed at the time, but which we later found when looking through the saved crash reports on their device. Because the alloc and free stacktraces of the allocation were recorded, we were able to quickly figure out the bug and report it to the application developers - the bug in this case was caused by user gesture input, and doesn't really have security impact, but it already illustrates some of the advantages of MTE.
- 2 Except for se (secure element), bluetooth, nfc, and the system server, due to these system apps explicitly setting their individual system properties to 'off' in the Pixel system image.
- 3 Enabling MTE in Chrome requires setting multiple command line flags, which on a non-rooted Android device requires configuring Chrome to load the command line flags from a file in /data/local/tmp. This is potentially unsafe, so we'd not suggest doing this, but if you'd like to experiment on a test device or for fuzzing, the following commands will allow you to run Chrome with MTE enabled:
- Having run these commands, we need to configure Chrome to read the command line file; this can be done by opening Chrome, browsing to chrome://flags#enable-command-line-on-non-rooted-devices, and setting the highlighted flag to "Enabled".Note that unfortunately this only applies to webpages viewed using the Chrome app, and not to other Chromium-based browsers or non-browser apps that use the Chromium based Android WebView to implement their rendering.

</details>

## Referências externas citadas

**Blog post / write-up**

- [Pixel 8 / Pixel 8 Pro](https://blog.google/products/pixel/google-pixel-8-pro/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.pt-BR.md) · [Próximo post →](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.pt-BR.md)
