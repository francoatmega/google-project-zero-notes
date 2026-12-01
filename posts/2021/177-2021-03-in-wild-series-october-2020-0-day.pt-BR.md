# 177 · In-the-Wild Series: October 2020 0-day discovery

> **Série ITW: descoberta de 0-days em outubro de 2020**

🇺🇸 [Read in English](177-2021-03-in-wild-series-october-2020-0-day.md)

| | |
|---|---|
| **Data** | 2021-03-18 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~4 min (969 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow), [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain) |
| **Palavras-chave** | `in-the-wild-series`, `october-2020` |
| **CVEs** | [CVE-2020-15999](https://www.cve.org/CVERecord?id=CVE-2020-15999), [CVE-2020-16009](https://www.cve.org/CVERecord?id=CVE-2020-16009), [CVE-2020-16010](https://www.cve.org/CVERecord?id=CVE-2020-16010), [CVE-2020-17087](https://www.cve.org/CVERecord?id=CVE-2020-17087), [CVE-2020-27930](https://www.cve.org/CVERecord?id=CVE-2020-27930), [CVE-2020-27932](https://www.cve.org/CVERecord?id=CVE-2020-27932), [CVE-2020-27950](https://www.cve.org/CVERecord?id=CVE-2020-27950) |
| **Série** | [In-the-Wild Series (watering hole de 2020)](../../README.pt-BR.md#series-itw-series-2020) — parte 7 de 7 · ← [parte anterior](../../posts/2021/167-2021-01-in-wild-series-android-post-exploitation.pt-BR.md) |
| **Post original** | https://projectzero.google/2021/03/in-wild-series-october-2020-0-day.html |

## Resumo

Mesmo grupo voltou com 7 0-days (Chrome, Android, Windows, iOS); resumo do que aconteceu.

## Checklist de estudo

- [ ] Campanha de outubro de 2020
- [ ] Velocidade de troca de 0-days

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 167 Série ITW: pós-exploração Android](../../posts/2021/167-2021-01-in-wild-series-android-post-exploitation.pt-BR.md "Série ITW: pós-exploração Android")
- [🟢 171 Introdução à série In-the-Wild](../../posts/2021/171-2021-01-introducing-in-wild-series.pt-BR.md "Introdução à série In-the-Wild")

<details><summary>Seções do post original</summary>

- What happened
- The exploits
- Conclusion

</details>

## Referências externas citadas

**RCA / material do Project Zero**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2020-15999](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-15999.html)
- [CVE-2020-17087](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-17087.html)
- [CVE-2020-16009](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-16009.html)
- [CVE-2020-16010](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-16010.html)
- [CVE-2020-27930](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27930.html)
- [CVE-2020-27950](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27950.html)
- [CVE-2020-27932](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2020/CVE-2020-27932.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md) · [Próximo post →](../../posts/2021/178-2021-04-who-contains-containers.pt-BR.md)
