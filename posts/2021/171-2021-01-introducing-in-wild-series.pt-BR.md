# 171 · Introducing the In-the-Wild Series

> **Introdução à série In-the-Wild**

🇺🇸 [Read in English](171-2021-01-introducing-in-wild-series.md)

| | |
|---|---|
| **Data** | 2021-01-12 |
| **Autor** | Project Zero |
| **Tempo de leitura** | ~4 min (823 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Técnicas** | [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `watering-hole`, `tag`, `in-the-wild-series` |
| **CVEs** | [CVE-2020-0938](https://www.cve.org/CVERecord?id=CVE-2020-0938), [CVE-2020-1020](https://www.cve.org/CVERecord?id=CVE-2020-1020), [CVE-2020-1027](https://www.cve.org/CVERecord?id=CVE-2020-1027), [CVE-2020-6418](https://www.cve.org/CVERecord?id=CVE-2020-6418) |
| **Série** | [In-the-Wild Series (watering hole de 2020)](../../README.pt-BR.md#series-itw-series-2020) — parte 1 de 7 · [próxima parte](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.pt-BR.md) → |
| **Post original** | https://projectzero.google/2021/01/introducing-in-wild-series.html |

## Resumo

Apresenta a série de 6 posts sobre um watering hole de 2020 descoberto com o TAG, usando 0-days de Chrome, Windows e Android em cadeias sofisticadas.

## Checklist de estudo

- [ ] Contexto da campanha
- [ ] Estrutura da série

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>

## Leia antes

- [🟢 148 Detection Deficit: 0-days ITW em 2019](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md "Detection Deficit: 0-days ITW em 2019")
- [🔴 166 Série ITW: exploits Android](../../posts/2021/166-2021-01-in-wild-series-android-exploits.pt-BR.md "Série ITW: exploits Android")
- [🟡 167 Série ITW: pós-exploração Android](../../posts/2021/167-2021-01-in-wild-series-android-post-exploitation.pt-BR.md "Série ITW: pós-exploração Android")
- [🔴 168 Série ITW: exploits do Chrome](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.pt-BR.md "Série ITW: exploits do Chrome")
- [🔴 169 Série ITW: Chrome "Infinity Bug"](../../posts/2021/169-2021-01-in-wild-series-chrome-infinity-bug.pt-BR.md "Série ITW: Chrome 'Infinity Bug'")
- [🔴 170 Série ITW: exploits Windows](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.pt-BR.md "Série ITW: exploits Windows")

## Leia depois (posts posteriores que citam este)

- [🟢 177 Série ITW: descoberta de 0-days em outubro de 2020](../../posts/2021/177-2021-03-in-wild-series-october-2020-0-day.pt-BR.md "Série ITW: descoberta de 0-days em outubro de 2020")

## Referências externas citadas

**RCA / material do Project Zero**

- [CVE-2020-6418](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-6418.html)
- [CVE-2020-0938](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-0938.html)
- [CVE-2020-1020](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-1020.html)
- [CVE-2020-1027](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-1027.html)
- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.pt-BR.md) · [Próximo post →](../../posts/2021/172-2021-01-hunting-for-bugs-in-windows-mini-filter.pt-BR.md)
