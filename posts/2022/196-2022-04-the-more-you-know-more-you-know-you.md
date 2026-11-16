# The More You Know, The More You Know You Don’t Know

> **The More You Know... 0-days ITW em 2021**

| Campo | Valor |
|---|---|
| Nº | 196 |
| Data | 2022-04-19 |
| Autor | Maddie Stone |
| Tamanho | ~6186 palavras (~27 min de leitura) |
| Tags | `ITW`, `análise anual` |
| Link | https://projectzero.google/2022/04/the-more-you-know-more-you-know-you.html |

## Resumo

2021 foi recorde em 0-days ITW detectados (58); mais detecção e disclosure, mas técnicas antigas e bugs semelhantes.

## Tópicos para estudar

- [ ] Tendências de 2021
- [ ] Classes de bugs repetidas
- [ ] Por plataforma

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)

**Talk / Slides / Vídeo**

- [CVE-2016-4654](https://www.blackhat.com/docs/us-16/materials/us-16-Wang-Pangu-9-Internals.pdf)
- [Presented on this vulnerability at zer0con 2021](https://github.com/wangtielei/Slides/blob/main/zer0con21.pdf)

**Blog post / Write-up**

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

**Root Cause Analysis / material do próprio PZ**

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


## Posts do Project Zero citados neste post

- [104 — voucher_swap: Exploiting MIG reference counting in iOS 12](../2019/104-2019-01-voucherswap-exploiting-mig-reference.md)
- [122 — In-the-wild iOS Exploit Chain 5](../2019/122-2019-08-in-wild-ios-exploit-chain-5.md)
- [148 — Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019](../2020/148-2020-07-detection-deficit-year-in-review-of-0.md)
- [160 — Attacking the Qualcomm Adreno GPU](../2020/160-2020-09-attacking-qualcomm-adreno-gpu.md)
- [176 — Déjà vu-lnerability](../2021/176-2021-02-deja-vu-lnerability.md)
- [189 — A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../2021/189-2021-12-a-deep-dive-into-nso-zero-click.md)
- [193 — FORCEDENTRY: Sandbox Escape](193-2022-03-forcedentry-sandbox-escape.md)

---
[⬅ Voltar ao índice](../../README.md)
