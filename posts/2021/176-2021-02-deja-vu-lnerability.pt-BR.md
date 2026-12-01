# 176 · Déjà vu-lnerability

> **Déjà vu-lnerability**

🇺🇸 [Read in English](176-2021-02-deja-vu-lnerability.md)

| | |
|---|---|
| **Data** | 2021-02-03 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~23 min (5197 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis), [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `variants`, `incomplete-patches`, `jscript`, `splwow64` |
| **CVEs** | [CVE-2014-9665](https://www.cve.org/CVERecord?id=CVE-2014-9665), [CVE-2018-8653](https://www.cve.org/CVERecord?id=CVE-2018-8653), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2020-0674](https://www.cve.org/CVERecord?id=CVE-2020-0674), [CVE-2020-0986](https://www.cve.org/CVERecord?id=CVE-2020-0986), [CVE-2020-15999](https://www.cve.org/CVERecord?id=CVE-2020-15999), [CVE-2020-6820](https://www.cve.org/CVERecord?id=CVE-2020-6820) |
| **Série** | [Revisão anual de 0-days in-the-wild](../../README.pt-BR.md#series-itw-year-review) — parte 2 de 4 · ← [parte anterior](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md) · [próxima parte](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md) → |
| **Post original** | https://projectzero.google/2021/02/deja-vu-lnerability.html |

## Resumo

Dos 0-days ITW de 2020, 25% eram variantes de bugs já conhecidos; analisa casos (JScript, Firefox, Chrome, splwow64) e defende patches completos e variant analysis.

## Checklist de estudo

- [ ] Variantes de vulnerabilidades
- [ ] Patches incompletos
- [ ] Variant analysis como defesa

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Dados e root cause analyses de 0-days explorados in-the-wild.

## Leia antes

- [🟢 148 Detection Deficit: 0-days ITW em 2019](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md "Detection Deficit: 0-days ITW em 2019")
- [🔴 169 Série ITW: Chrome "Infinity Bug"](../../posts/2021/169-2021-01-in-wild-series-chrome-infinity-bug.pt-BR.md "Série ITW: Chrome 'Infinity Bug'")

## Leia depois (posts posteriores que citam este)

- [🟢 196 The More You Know... 0-days ITW em 2021](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021")
- [🟡 198 Autópsia de um 0-day zumbi](../../posts/2022/198-2022-06-an-autopsy-on-zombie-in-wild-0-day.pt-BR.md "Autópsia de um 0-day zumbi")
- [🟢 200 0-days ITW de 2022... até agora](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora")

<details><summary>Seções do post original</summary>

- This vulnerability looks familiar 🤔
- Internet Explorer JScript CVE-2020-0674
- CVE-2018-8653
- CVE-2019-1367
- CVE-2019-1429
- CVE-2020-0674
- CVE-2020-0968
- Firefox CVE-2020-6820
- Chrome for Android CVE-2020-6572
- Windows splwow64 CVE-2020-0986
- Freetype CVE-2020-15999
- Apple Safari CVE-2020-27930
- Exploited 0-days not properly fixed… 😭
- Internet Explorer JScript CVE-2020-0674
- Google Chrome CVE-2019-13674
- Windows splwow64 CVE-2020-0986
- Correct and comprehensive patches

</details>

## Referências externas citadas

**Paper / PDF**

- [TiYunZong: An Exploit Chain to Remotely Root Modern Android Devices](https://github.com/secmob/TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices/blob/master/us-20-Gong-TiYunZong-An-Exploit-Chain-to-Remotely-Root-Modern-Android-Devices-wp.pdf)

**Talk / slides / vídeo**

- [my talk at BluehatIL 2020 (YouTube)](https://www.youtube.com/watch?v=mC1Pwsdy814)
- [Ki Chan Ahn at OffensiveCon 2020](https://www.youtube.com/watch?v=fTNzylTMYks)

**Blog post / write-up**

- [Identifying vulnerabilities and protecting you phishing](https://www.blog.google/threat-analysis-group/identifying-vulnerabilities-and-protecting-you-phishing/)
- [Ie scripting flaw still a threat to unpatched systems analyzing cve 2018 8653](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/ie-scripting-flaw-still-a-threat-to-unpatched-systems-analyzing-cve-2018-8653/)
- [Great write-up from ByteRaptors](https://byteraptors.github.io/windows/exploitation/2020/05/24/sandboxescape.html)

**RCA / material do Project Zero**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.pt-BR.md) · [Próximo post →](../../posts/2021/177-2021-03-in-wild-series-october-2020-0-day.pt-BR.md)
