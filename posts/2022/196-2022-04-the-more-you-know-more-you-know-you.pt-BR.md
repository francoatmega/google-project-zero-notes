# 196 · The More You Know, The More You Know You Don’t Know

> **The More You Know... 0-days ITW em 2021**

🇺🇸 [Read in English](196-2022-04-the-more-you-know-more-you-know-you.md)

| | |
|---|---|
| **Data** | 2022-04-19 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~26 min (5925 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `0day-itw`, `year-in-review`, `2021` |
| **CVEs** | [CVE-2021-21166](https://www.cve.org/CVERecord?id=CVE-2021-21166), [CVE-2021-26411](https://www.cve.org/CVERecord?id=CVE-2021-26411), [CVE-2021-30632](https://www.cve.org/CVERecord?id=CVE-2021-30632), [CVE-2021-30860](https://www.cve.org/CVERecord?id=CVE-2021-30860), [CVE-2021-30869](https://www.cve.org/CVERecord?id=CVE-2021-30869), [CVE-2021-33742](https://www.cve.org/CVERecord?id=CVE-2021-33742), [CVE-2021-40444](https://www.cve.org/CVERecord?id=CVE-2021-40444), [CVE-2021-42321](https://www.cve.org/CVERecord?id=CVE-2021-42321) |
| **Série** | [Revisão anual de 0-days in-the-wild](../../README.pt-BR.md#series-itw-year-review) — parte 3 de 4 · ← [parte anterior](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md) · [próxima parte](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md) → |
| **Post original** | https://projectzero.google/2022/04/the-more-you-know-more-you-know-you.html |

## Resumo

2021 foi recorde em 0-days ITW detectados (58); mais detecção e disclosure, mas técnicas antigas e bugs semelhantes.

## Checklist de estudo

- [ ] Tendências de 2021
- [ ] Classes de bugs repetidas
- [ ] Por plataforma

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Dados e root cause analyses de 0-days explorados in-the-wild.

## Leia antes

- [🔴 104 voucher_swap: explorando refcount do MIG no iOS 12](../../posts/2019/104-2019-01-voucherswap-exploiting-mig-reference.pt-BR.md "voucher_swap: explorando refcount do MIG no iOS 12")
- [🔴 122 Cadeia de exploits iOS ITW 5](../../posts/2019/122-2019-08-in-wild-ios-exploit-chain-5.pt-BR.md "Cadeia de exploits iOS ITW 5")
- [🟢 148 Detection Deficit: 0-days ITW em 2019](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md "Detection Deficit: 0-days ITW em 2019")
- [🔴 160 Atacando a GPU Qualcomm Adreno](../../posts/2020/160-2020-09-attacking-qualcomm-adreno-gpu.pt-BR.md "Atacando a GPU Qualcomm Adreno")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md "Déjà vu-lnerability")
- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")
- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")

## Leia depois (posts posteriores que citam este)

- [🟢 200 0-days ITW de 2022... até agora](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora")

<details><summary>Seções do post original</summary>

- Executive Summary
- A Record Year for In-the-Wild 0-days
- More detection
- More disclosure
- New Year, Old Techniques
- Chromium (Chrome)
- WebKit (Safari)
- Internet Explorer
- Windows
- iOS/macOS
- Android
- Microsoft Exchange Server
- Outstanding Questions
- Where are the [x] 0-days?
- Do some vendors have no known in-the-wild 0-days because they’ve never been found or because they don’t publicly disclose?
- Are we seeing the same bug patterns because that’s what we know how to detect?
- Where are the spl0itz?
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)

**Talk / slides / vídeo**

- [CVE-2016-4654](https://www.blackhat.com/docs/us-16/materials/us-16-Wang-Pangu-9-Internals.pdf)
- [Presented on this vulnerability at zer0con 2021](https://github.com/wangtielei/Slides/blob/main/zer0con21.pdf)

**Blog post / write-up**

- [About the pegasus project](https://forbiddenstories.org/about-the-pegasus-project/)
- [Hooking candiru another mercenary spyware vendor comes into focus](https://citizenlab.ca/2021/07/hooking-candiru-another-mercenary-spyware-vendor-comes-into-focus/)
- [Devices of palestinian human rights defenders hacked with nso groups pegasus spyware 2](https://www.amnesty.org/en/latest/research/2021/11/devices-of-palestinian-human-rights-defenders-hacked-with-nso-groups-pegasus-spyware-2/)
- [CVE-2021-30869](https://blog.google/threat-analysis-group/analyzing-watering-hole-campaign-using-macos-exploits/)
- [One day short of a fullchain android](https://securitylab.github.com/research/one_day_short_of_a_fullchain_android/)
- [Hafnium targeting exchange servers](https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/)
- [Unpatched microsoft exchange servers vulnerable cve 2020 0688](https://www.cisa.gov/uscert/ncas/current-activity/2020/03/10/unpatched-microsoft-exchange-servers-vulnerable-cve-2020-0688)
- [Breaking news new york times journalist ben hubbard pegasus](https://citizenlab.ca/2021/10/breaking-news-new-york-times-journalist-ben-hubbard-pegasus/)
- [Over](https://www.amnesty.org/en/documents/doc10/4491/2021/en/)
- [Pegasus the new global weapon for silencing journalists](https://forbiddenstories.org/pegasus-the-new-global-weapon-for-silencing-journalists/)
- [Exclusive us state department phones hacked with israeli company spyware sources 2021 12 03](https://www.reuters.com/technology/exclusive-us-state-department-phones-hacked-with-israeli-company-spyware-sources-2021-12-03/)
- [Update campaign targeting security researchers](https://blog.google/threat-analysis-group/update-campaign-targeting-security-researchers/)

**RCA / material do Project Zero**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2021-30632](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-30632.html)
- [CVE-2021-37975](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-37975.html)
- [CVE-2021-21166](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-21166.html)
- [CVE-2021-38000](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-38000.html)
- [CVE-2019-13720](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2019/CVE-2019-13720.html)
- [CVE-2020-16009](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-16009.html)
- [CVE-2021-30858](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-30858.html)
- [CVE-2021-1879](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1879.html)
- [CVE-2021-26411](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-26411.html)
- [CVE-2021-33742](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2021/CVE-2021-33742.html)
- [CVE-2021-33742](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-33742.html)
- [CVE-2021-1732](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1732.html)
- [CVE-2022-21882](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-21882.html)
- [CVE-2020-27932](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-27932.html)
- [CVE-2020-27950](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2020/CVE-2020-27950.html)
- [CVE-2019-2215](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2019/CVE-2019-2215.html)
- [CVE-2021-1905](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2021/CVE-2021-1905.html)
- [CVE-2021-1048](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-1048.html)
- [CVE-2021-26855](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-26855.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/195-2022-04-cve-2021-1782-ios-in-wild-vulnerability.pt-BR.md) · [Próximo post →](../../posts/2022/197-2022-05-release-of-technical-report-into-amd.pt-BR.md)
