# Using Binary Diffing to Discover Windows Kernel Memory Disclosure Bugs

> **Binary diffing para descobrir memory disclosure no kernel Windows**

| Campo | Valor |
|---|---|
| Nº | 078 |
| Data | 2017-10-05 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~2371 palavras (~10 min de leitura) |
| Tags | `Windows kernel`, `patch diffing`, `info leak` |
| Link | https://projectzero.google/2017/10/using-binary-diffing-to-discover.html |

## Resumo

Usa diff de builds (ex.: memsets adicionados em patches) para encontrar bugs de disclosure de memória não inicializada no win32k, inclusive variantes não corrigidas.

## Tópicos para estudar

- [ ] Patch diffing
- [ ] Memória de kernel não inicializada
- [ ] Variant analysis a partir de patches

<details><summary>Seções do post original</summary>

- Chasing memset calls
- win32k!NtGdiGetFontResourceInfoInternalW (CVE-2017-8684)
- win32k!NtGdiEngCreatePalette (CVE-2017-8685)
- Conclusions
- References

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Isec 2012 beist slides](https://beistlab.files.wordpress.com/2012/10/isec_2012_beist_slides.pdf)

**Talk / Slides / Vídeo**

- [BHUSA09 Oh DiffingBinaries SLIDES](http://www.blackhat.com/presentations/bh-usa-09/OH/BHUSA09-Oh-DiffingBinaries-SLIDES.pdf)
- [Ht t10 bruh do you even diff diffing microsoft patches to find vulnerabilities](https://www.rsaconference.com/writable/presentations/file_upload/ht-t10-bruh_-do-you-even-diff-diffing-microsoft-patches-to-find-vulnerabilities.pdf)
- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)


---
[⬅ Voltar ao índice](../../README.md)
