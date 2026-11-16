# The curious tale of a fake Carrier.app

> **A curiosa história de um Carrier.app falso**

| Campo | Valor |
|---|---|
| Nº | 199 |
| Data | 2022-06-23 |
| Autor | Ian Beer |
| Tamanho | ~4630 palavras (~20 min de leitura) |
| Tags | `iOS`, `malware`, `DCP`, `ITW` |
| Link | https://projectzero.google/2022/06/curious-case-carrier-app.html |

## Resumo

App falso de operadora distribuído fora da App Store explorava bug no driver DCP (display coprocessor) do iOS.

## Tópicos para estudar

- [ ] Distribuição via enterprise/carrier
- [ ] Display Co-Processor
- [ ] Exploração de driver

<details><summary>Seções do post original</summary>

- App structure
- Something's missing? Or am I missing something?
- DCP?
- Setting the stage
- My kingdom for a .dSYM!
- Day 1; Instruction 1
- Object structure
- Exploit flow
- Exploit flow: the other side
- Memory Mapping
- SetBlock_Impl
- sudo make me a DART mapping
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [SP20608 Apple M1 System on Chip Sample](https://www.systemplus.fr/wp-content/uploads/2020/12/SP20608-Apple-M1-System-on-Chip-Sample.pdf)

**Blog post / Write-up**

- [TAG has published an additional post with more details around the targeting and the actor](https://blog.google/threat-analysis-group/italian-spyware-vendor-targets-users-in-italy-and-kazakhstan/)
- [Progress report august 2021](https://asahilinux.org/2021/08/progress-report-august-2021/)
- [September 2021](https://asahilinux.org/2021/10/progress-report-september-2021/)
- [Tech Insights](https://www.techinsights.com/blog/two-new-apple-socs-two-market-events-apple-a14-and-m1)


## Posts do Project Zero citados neste post

- [079 — Over The Air - Vol. 2, Pt. 3: Exploiting The Wi-Fi Stack on Apple Devices](../2017/079-2017-10-over-air-vol-2-pt-3-exploiting-wi-fi.md)
- [193 — FORCEDENTRY: Sandbox Escape](193-2022-03-forcedentry-sandbox-escape.md)

---
[⬅ Voltar ao índice](../../README.md)
