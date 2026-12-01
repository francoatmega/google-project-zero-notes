# 199 · The curious tale of a fake Carrier.app

> **A curiosa história de um Carrier.app falso**

🇺🇸 [Read in English](199-2022-06-curious-case-carrier-app.md)

| | |
|---|---|
| **Data** | 2022-06-23 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~20 min (4608 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Firmware, TEE e baseband](../../TOPICS.pt-BR.md#components-firmware) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `dcp`, `display-coprocessor`, `carrier-app`, `malware` |
| **CVEs** | [CVE-2021-30983](https://www.cve.org/CVERecord?id=CVE-2021-30983) |
| **Post original** | https://projectzero.google/2022/06/curious-case-carrier-app.html |

## Resumo

App falso de operadora distribuído fora da App Store explorava bug no driver DCP (display coprocessor) do iOS.

## Checklist de estudo

- [ ] Distribuição via enterprise/carrier
- [ ] Display Co-Processor
- [ ] Exploração de driver

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) — Framework em C para patchear firmware de chips Wi-Fi Broadcom — prática com o firmware atacado em Over The Air. <sub>ferramenta · avançado</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 079 Over The Air Vol.2 Pt.3 - do chip Wi-Fi ao kernel XNU](../../posts/2017/079-2017-10-over-air-vol-2-pt-3-exploiting-wi-fi.pt-BR.md "Over The Air Vol.2 Pt.3 - do chip Wi-Fi ao kernel XNU")
- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")

## Leia depois (posts posteriores que citam este)

- [🟢 200 0-days ITW de 2022... até agora](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora")
- [🔴 204 A Very Powerful Clipboard: cadeia ITW Samsung](../../posts/2022/204-2022-11-a-very-powerful-clipboard-samsung-in-the-wild-exploit-chain.pt-BR.md "A Very Powerful Clipboard: cadeia ITW Samsung")
- [🔴 213 MTE na prática, parte 3: o kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md "MTE na prática, parte 3: o kernel")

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

## Referências externas citadas

**Paper / PDF**

- [SP20608 Apple M1 System on Chip Sample](https://www.systemplus.fr/wp-content/uploads/2020/12/SP20608-Apple-M1-System-on-Chip-Sample.pdf)

**Blog post / write-up**

- [TAG has published an additional post with more details around the targeting and the actor](https://blog.google/threat-analysis-group/italian-spyware-vendor-targets-users-in-italy-and-kazakhstan/)
- [Progress report august 2021](https://asahilinux.org/2021/08/progress-report-august-2021/)
- [September 2021](https://asahilinux.org/2021/10/progress-report-september-2021/)
- [Tech Insights](https://www.techinsights.com/blog/two-new-apple-socs-two-market-events-apple-a14-and-m1)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/198-2022-06-an-autopsy-on-zombie-in-wild-0-day.pt-BR.md) · [Próximo post →](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md)
