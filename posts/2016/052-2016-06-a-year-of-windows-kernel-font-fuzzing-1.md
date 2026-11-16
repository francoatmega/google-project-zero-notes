# A year of Windows kernel font fuzzing #1: the results

> **Um ano de fuzzing de fontes no kernel Windows #1 - resultados**

| Campo | Valor |
|---|---|
| Nº | 052 |
| Data | 2016-06-27 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~3301 palavras (~14 min de leitura) |
| Tags | `Windows kernel`, `fonts`, `fuzzing` |
| Link | https://projectzero.google/2016/06/a-year-of-windows-kernel-font-fuzzing-1_27.html |

## Resumo

Visão geral do esforço de fuzzing em escala de TrueType/OpenType no kernel Windows: 16 vulnerabilidades, e colisões com 0-day da HackingTeam e bug do pwn2own.

## Tópicos para estudar

- [ ] Font rasterization no kernel (win32k)
- [ ] Fuzzing em escala
- [ ] Bug collisions com atacantes reais

<details><summary>Seções do post original</summary>

- Background
- Addressing the font software security posture problem
- Results
- Collisions
- The HackingTeam 0-day bug collision
- The pwn2own bug collision
- Closing thoughts

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [This Time Font hunt you down in 4 bytes](http://www.slideshare.net/PeterHlavaty/windows-kernel-exploitation-this-time-font-hunt-you-down-in-4-bytes)

**Blog post / Write-up**

- [Hacking team part5 atmfd 0day 2](http://blogs.360.cn/blog/hacking-team-part5-atmfd-0day-2/)
- [Exploiting cve 2015 2426 and how i ported it to a recent windows 8.1 64 bit](https://www.nccgroup.trust/uk/about-us/newsroom-and-events/blogs/2015/september/exploiting-cve-2015-2426-and-how-i-ported-it-to-a-recent-windows-8.1-64-bit/)
- [ZDI-15-388 advisory](http://zerodayinitiative.com/advisories/ZDI-15-388/)
- [CVE-2015-2387](http://blog.trendmicro.com/trendlabs-security-intelligence/a-look-at-the-open-type-font-manager-vulnerability-from-the-hacking-team-leak/)


## Posts do Project Zero citados neste post

- [029 — One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](../2015/029-2015-07-one-font-vulnerability-to-rule-them-all.md)

---
[⬅ Voltar ao índice](../../README.md)
