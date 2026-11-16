# A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution

> **NSO zero-click iMessage (FORCEDENTRY): RCE**

| Campo | Valor |
|---|---|
| Nº | 189 |
| Data | 2021-12-15 |
| Autor | Ian Beer |
| Tamanho | ~3155 palavras (~14 min de leitura) |
| Tags | `iOS`, `iMessage`, `JBIG2`, `NSO`, `ITW` |
| Link | https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html |

## Resumo

Análise do exploit FORCEDENTRY: integer overflow em JBIG2 (CoreGraphics) via arquivo GIF/PDF, construindo um computador virtual de portas lógicas com operações JBIG2 para executar código.

## Tópicos para estudar

- [ ] Parsing de imagens em iMessage
- [ ] JBIG2 e integer overflow
- [ ] Computação com operações de bitmap (weird machine)

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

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


## Posts do Project Zero citados neste post

- [141 — Fuzzing ImageIO](../2020/141-2020-04-fuzzing-imageio.md)
- [175 — A Look at iMessage in iOS 14](175-2021-01-a-look-at-imessage-in-ios-14.md)

---
[⬅ Voltar ao índice](../../README.md)
