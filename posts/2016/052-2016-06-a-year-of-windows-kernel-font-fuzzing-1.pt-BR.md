# 052 · A year of Windows kernel font fuzzing #1: the results

> **Um ano de fuzzing de fontes no kernel Windows #1 - resultados**

🇺🇸 [Read in English](052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md)

| | |
|---|---|
| **Data** | 2016-06-27 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~14 min (3301 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Fontes](../../TOPICS.pt-BR.md#components-fonts) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `win32k`, `truetype`, `opentype`, `hackingteam`, `bug-collision` |
| **CVEs** | [CVE-2015-2387](https://www.cve.org/CVERecord?id=CVE-2015-2387), [CVE-2015-2426](https://www.cve.org/CVERecord?id=CVE-2015-2426), [CVE-2015-2455](https://www.cve.org/CVERecord?id=CVE-2015-2455) |
| **Série** | [Um ano de fuzzing de fontes no kernel Windows](../../README.pt-BR.md#series-windows-font-fuzzing) — parte 1 de 2 · [próxima parte](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2016/06/a-year-of-windows-kernel-font-fuzzing-1_27.html |

## Resumo

Visão geral do esforço de fuzzing em escala de TrueType/OpenType no kernel Windows: 16 vulnerabilidades, e colisões com 0-day da HackingTeam e bug do pwn2own.

## Checklist de estudo

- [ ] Font rasterization no kernel (win32k)
- [ ] Fuzzing em escala
- [ ] Bug collisions com atacantes reais

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/BrokenType](https://github.com/googleprojectzero/BrokenType) — Conjunto de ferramentas de fuzzing de fontes TrueType/OpenType (arquivado).

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")

## Leia depois (posts posteriores que citam este)

- [🟡 054 Um ano de fuzzing de fontes #2 - técnicas](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md "Um ano de fuzzing de fontes #2 - técnicas")
- [🟡 067 Notas sobre fuzzing do Uniscribe](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.pt-BR.md "Notas sobre fuzzing do Uniscribe")

<details><summary>Seções do post original</summary>

- Background
- Addressing the font software security posture problem
- Results
- Collisions
- The HackingTeam 0-day bug collision
- The pwn2own bug collision
- Closing thoughts

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [This Time Font hunt you down in 4 bytes](http://www.slideshare.net/PeterHlavaty/windows-kernel-exploitation-this-time-font-hunt-you-down-in-4-bytes)

**Blog post / write-up**

- [Hacking team part5 atmfd 0day 2](http://blogs.360.cn/blog/hacking-team-part5-atmfd-0day-2/)
- [Exploiting cve 2015 2426 and how i ported it to a recent windows 8.1 64 bit](https://www.nccgroup.trust/uk/about-us/newsroom-and-events/blogs/2015/september/exploiting-cve-2015-2426-and-how-i-ported-it-to-a-recent-windows-8.1-64-bit/)
- [ZDI-15-388 advisory](http://zerodayinitiative.com/advisories/ZDI-15-388/)
- [CVE-2015-2387](http://blog.trendmicro.com/trendlabs-security-intelligence/a-look-at-the-open-type-font-manager-vulnerability-from-the-hacking-team-leak/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/051-2016-06-exploiting-recursion-in-linux-kernel.pt-BR.md) · [Próximo post →](../../posts/2016/053-2016-06-how-to-compromise-enterprise-endpoint.pt-BR.md)
