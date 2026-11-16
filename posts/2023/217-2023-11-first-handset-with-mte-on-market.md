# First handset with MTE on the market

> **Primeiro celular com MTE no mercado (Pixel 8)**

| Campo | Valor |
|---|---|
| Nº | 217 |
| Data | 2023-11-03 |
| Autor | Mark Brand |
| Tamanho | ~1847 palavras (~8 min de leitura) |
| Tags | `Android`, `Pixel`, `MTE` |
| Link | https://projectzero.google/2023/11/first-handset-with-mte-on-market.html |

## Resumo

Com o Pixel 8, o MTE fica disponível em produção; Mark Brand mostra como habilitar MTE no sistema e no Chrome e os resultados de uso diário.

## Tópicos para estudar

- [ ] Habilitar MTE em Android
- [ ] MTE no Chrome
- [ ] Bugs encontrados no uso

<details><summary>Seções do post original</summary>

- Introduction
- Disclaimer
- 1 On a team member's device, a single MTE detection of a use-after-free bug happened last week. This resulted in a crash that wasn't noticed at the time, but which we later found when looking through the saved crash reports on their device. Because the alloc and free stacktraces of the allocation were recorded, we were able to quickly figure out the bug and report it to the application developers - the bug in this case was caused by user gesture input, and doesn't really have security impact, but it already illustrates some of the advantages of MTE.
- 2 Except for se (secure element), bluetooth, nfc, and the system server, due to these system apps explicitly setting their individual system properties to 'off' in the Pixel system image.
- 3 Enabling MTE in Chrome requires setting multiple command line flags, which on a non-rooted Android device requires configuring Chrome to load the command line flags from a file in /data/local/tmp. This is potentially unsafe, so we'd not suggest doing this, but if you'd like to experiment on a test device or for fuzzing, the following commands will allow you to run Chrome with MTE enabled:
- Having run these commands, we need to configure Chrome to read the command line file; this can be done by opening Chrome, browsing to chrome://flags#enable-command-line-on-non-rooted-devices, and setting the highlighted flag to "Enabled".Note that unfortunately this only applies to webpages viewed using the Chrome app, and not to other Chromium-based browsers or non-browser apps that use the Chromium based Android WebView to implement their rendering.

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Pixel 8 / Pixel 8 Pro](https://blog.google/products/pixel/google-pixel-8-pro/)


## Posts do Project Zero citados neste post

- [212 — MTE As Implemented, Part 2: Mitigation Case Studies](212-2023-08-mte-as-implemented-part-2-mitigation.md)

---
[⬅ Voltar ao índice](../../README.md)
