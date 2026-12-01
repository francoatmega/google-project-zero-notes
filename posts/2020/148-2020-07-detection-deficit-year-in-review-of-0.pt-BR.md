# 148 · Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019

> **Detection Deficit: 0-days ITW em 2019**

🇺🇸 [Read in English](148-2020-07-detection-deficit-year-in-review-of-0.md)

| | |
|---|---|
| **Data** | 2020-07-29 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~13 min (3020 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `0day-itw`, `year-in-review`, `detection` |
| **CVEs** | [CVE-2019-0676](https://www.cve.org/CVERecord?id=CVE-2019-0676), [CVE-2019-0703](https://www.cve.org/CVERecord?id=CVE-2019-0703), [CVE-2019-0797](https://www.cve.org/CVERecord?id=CVE-2019-0797), [CVE-2019-0808](https://www.cve.org/CVERecord?id=CVE-2019-0808), [CVE-2019-1132](https://www.cve.org/CVERecord?id=CVE-2019-1132), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2019-2215](https://www.cve.org/CVERecord?id=CVE-2019-2215) |
| **Série** | [Revisão anual de 0-days in-the-wild](../../README.pt-BR.md#series-itw-year-review) — parte 1 de 4 · [próxima parte](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md) → |
| **Post original** | https://projectzero.google/2020/07/detection-deficit-year-in-review-of-0.html |

## Resumo

Revisão dos 0-days ITW de 2019: por vendor, deep-dive da Microsoft (JScript), quem detecta e o déficit de detecção em mobile.

## Checklist de estudo

- [ ] Tracking de 0-days ITW
- [ ] Variantes e patches incompletos
- [ ] Detecção em mobile

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Dados e root cause analyses de 0-days explorados in-the-wild.

## Leia antes

- [🔴 123 Exploits JSC usados nas cadeias iOS](../../posts/2019/123-2019-08-jsc-exploits.pt-BR.md "Exploits JSC usados nas cadeias iOS")

## Leia depois (posts posteriores que citam este)

- [🟢 171 Introdução à série In-the-Wild](../../posts/2021/171-2021-01-introducing-in-wild-series.pt-BR.md "Introdução à série In-the-Wild")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md "Déjà vu-lnerability")
- [🟢 196 The More You Know... 0-days ITW em 2021](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021")

<details><summary>Seções do post original</summary>

- The Basics
- 0-days by Vendor
- Microsoft Deep-Dive
- Internet Explorer JScript 0-days CVE-2019-1367 and CVE-2019-1429
- Memory Corruption
- More Thoughts on Detection
- Who is doing the detecting?
- “Clandestine” 0-day reporting
- 0-day Detection on Mobile Platforms
- Detection on Other Platforms
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Smashing the Stack for Fun and Profit](http://phrack.org/issues/49/14.html)

**Blog post / write-up**

- [Identifying vulnerabilities and protecting you phishing](https://www.blog.google/threat-analysis-group/identifying-vulnerabilities-and-protecting-you-phishing/)

**RCA / material do Project Zero**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE 2019 1367](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1367.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/147-2020-07-mms-exploit-part-3-constructing-primitives.pt-BR.md) · [Próximo post →](../../posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.pt-BR.md)
