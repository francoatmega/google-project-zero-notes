# 078 · Using Binary Diffing to Discover Windows Kernel Memory Disclosure Bugs

> **Binary diffing para descobrir memory disclosure no kernel Windows**

🇺🇸 [Read in English](078-2017-10-using-binary-diffing-to-discover.md)

| | |
|---|---|
| **Data** | 2017-10-05 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~10 min (2371 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory), [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `win32k`, `binary-diffing`, `memset` |
| **CVEs** | [CVE-2017-8680](https://www.cve.org/CVERecord?id=CVE-2017-8680), [CVE-2017-8684](https://www.cve.org/CVERecord?id=CVE-2017-8684), [CVE-2017-8685](https://www.cve.org/CVERecord?id=CVE-2017-8685) |
| **Post original** | https://projectzero.google/2017/10/using-binary-diffing-to-discover.html |

## Resumo

Usa diff de builds (ex.: memsets adicionados em patches) para encontrar bugs de disclosure de memória não inicializada no win32k, inclusive variantes não corrigidas.

## Checklist de estudo

- [ ] Patch diffing
- [ ] Memória de kernel não inicializada
- [ ] Variant analysis a partir de patches

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>

<details><summary>Seções do post original</summary>

- Chasing memset calls
- win32k!NtGdiGetFontResourceInfoInternalW (CVE-2017-8684)
- win32k!NtGdiEngCreatePalette (CVE-2017-8685)
- Conclusions
- References

</details>

## Referências externas citadas

**Paper / PDF**

- [Isec 2012 beist slides](https://beistlab.files.wordpress.com/2012/10/isec_2012_beist_slides.pdf)

**Talk / slides / vídeo**

- [BHUSA09 Oh DiffingBinaries SLIDES](http://www.blackhat.com/presentations/bh-usa-09/OH/BHUSA09-Oh-DiffingBinaries-SLIDES.pdf)
- [Ht t10 bruh do you even diff diffing microsoft patches to find vulnerabilities](https://www.rsaconference.com/writable/presentations/file_upload/ht-t10-bruh_-do-you-even-diff-diffing-microsoft-patches-to-find-vulnerabilities.pdf)
- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/077-2017-10-over-air-vol-2-pt-2-exploiting-wi-fi.pt-BR.md) · [Próximo post →](../../posts/2017/079-2017-10-over-air-vol-2-pt-3-exploiting-wi-fi.pt-BR.md)
