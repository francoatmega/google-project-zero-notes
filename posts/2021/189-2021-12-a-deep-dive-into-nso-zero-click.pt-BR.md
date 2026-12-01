# 189 · A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution

> **NSO zero-click iMessage (FORCEDENTRY): RCE**

🇺🇸 [Read in English](189-2021-12-a-deep-dive-into-nso-zero-click.md)

| | |
|---|---|
| **Data** | 2021-12-15 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~14 min (3141 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click), [Weird machines](../../TOPICS.pt-BR.md#techniques-weird-machine) |
| **Palavras-chave** | `forcedentry`, `nso`, `jbig2`, `coregraphics`, `pdf` |
| **CVEs** | [CVE-2021-30860](https://www.cve.org/CVERecord?id=CVE-2021-30860) |
| **Série** | [FORCEDENTRY (exploit de iMessage da NSO)](../../README.pt-BR.md#series-forcedentry) — parte 1 de 2 · [próxima parte](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md) → |
| **Post original** | https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html |

## Resumo

Análise do exploit FORCEDENTRY: integer overflow em JBIG2 (CoreGraphics) via arquivo GIF/PDF, construindo um computador virtual de portas lógicas com operações JBIG2 para executar código.

## Checklist de estudo

- [ ] Parsing de imagens em iMessage
- [ ] JBIG2 e integer overflow
- [ ] Computação com operações de bitmap (weird machine)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 141 Fuzzing do ImageIO](../../posts/2020/141-2020-04-fuzzing-imageio.pt-BR.md "Fuzzing do ImageIO")
- [🟡 175 Um olhar no iMessage do iOS 14 (BlastDoor)](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.pt-BR.md "Um olhar no iMessage do iOS 14 (BlastDoor)")

## Leia depois (posts posteriores que citam este)

- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")
- [🟢 196 The More You Know... 0-days ITW em 2021](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021")
- [🔴 232 Blasting Past WebP (BLASTPASS)](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md "Blasting Past WebP (BLASTPASS)")
- [🔴 241 Exploit Android ITW via DNG](../../posts/2025/241-2025-12-android-itw-dng.pt-BR.md "Exploit Android ITW via DNG")

## Referências externas citadas

**Blog post / write-up**

- [Countering cyber proliferation zeroing in on access as a service](https://www.atlanticcouncil.org/in-depth-research-reports/report/countering-cyber-proliferation-zeroing-in-on-access-as-a-service/)
- [Surveillance technology at the fair](https://www.atlanticcouncil.org/in-depth-research-reports/issue-brief/surveillance-technology-at-the-fair/)
- [Human rights policy](https://www.nsogroup.com/governance/human-rights-policy/)
- [Stopping the press new york times journalist targeted by saudi linked pegasus spyware operator](https://citizenlab.ca/2020/01/stopping-the-press-new-york-times-journalist-targeted-by-saudi-linked-pegasus-spyware-operator/)
- [Morocco human rights defenders targeted with nso groups spyware](https://www.amnesty.org/en/latest/research/2019/10/morocco-human-rights-defenders-targeted-with-nso-groups-spyware/)
- [Bahrain hacks activists with nso group zero click iphone exploits](https://citizenlab.ca/2021/08/bahrain-hacks-activists-with-nso-group-zero-click-iphone-exploits/)
- [Amnesty international among targets of nso powered campaign](https://www.amnesty.org/en/latest/research/2018/08/amnesty-international-among-targets-of-nso-powered-campaign/)
- [Commerce adds nso group and other foreign companies entity list](https://www.commerce.gov/news/press-releases/2021/11/commerce-adds-nso-group-and-other-foreign-companies-entity-list)
- [Million Dollar Dissident from 2016](https://citizenlab.ca/2016/08/million-dollar-dissident-iphone-zero-day-nso-group-uae/)
- [D. Kriesel's blog has some motivating examples](http://www.dkriesel.com/en/blog/2013/0802_xerox-workcentres_are_switching_written_numbers_when_scanning)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/188-2021-12-this-shouldnt-have-happened.pt-BR.md) · [Próximo post →](../../posts/2022/190-2022-01-zooming-in-on-zero-click-exploits.pt-BR.md)
