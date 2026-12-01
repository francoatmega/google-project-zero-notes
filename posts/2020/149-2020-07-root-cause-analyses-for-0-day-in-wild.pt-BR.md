# 149 · Root Cause Analyses for 0-day In-the-Wild Exploits

> **RCAs de 0-days ITW**

🇺🇸 [Read in English](149-2020-07-root-cause-analyses-for-0-day-in-wild.md)

| | |
|---|---|
| **Data** | 2020-07-29 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~3 min (777 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Técnicas** | [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `root-cause-analysis`, `rca-template` |
| **CVEs** | [CVE-2019-1107](https://www.cve.org/CVERecord?id=CVE-2019-1107), [CVE-2019-1367](https://www.cve.org/CVERecord?id=CVE-2019-1367), [CVE-2019-13720](https://www.cve.org/CVERecord?id=CVE-2019-13720), [CVE-2019-1429](https://www.cve.org/CVERecord?id=CVE-2019-1429), [CVE-2019-1458](https://www.cve.org/CVERecord?id=CVE-2019-1458), [CVE-2019-2215](https://www.cve.org/CVERecord?id=CVE-2019-2215), [CVE-2019-7286](https://www.cve.org/CVERecord?id=CVE-2019-7286), [CVE-2019-7287](https://www.cve.org/CVERecord?id=CVE-2019-7287) |
| **Post original** | https://projectzero.google/2020/07/root-cause-analyses-for-0-day-in-wild.html |

## Resumo

Início da publicação de root cause analyses dos 0-days ITW, com template e objetivos.

## Checklist de estudo

- [ ] Template de RCA
- [ ] Aprender com 0-days ITW

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) — Dados e root cause analyses de 0-days explorados in-the-wild.

<details><summary>Seções do post original</summary>

- Posted by Maddie Stone, Project Zero

</details>

## Referências externas citadas

**Blog post / write-up**

- [Google's Threat Analysis Group](https://blog.google/threat-analysis-group)

**RCA / material do Project Zero**

- [0-Day Exploit Root Cause Analyses](https://googleprojectzero.github.io/0days-in-the-wild/rca.html)
- [CVE-2019-7286](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-7286.html)
- [CVE-2019-7287](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-7287.html)
- [CVE-2019-1107](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-11707.html)
- [CVE 2019 1367](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1367.html)
- [CVE-2019-2215](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-2215.html)
- [CVE-2019-13720](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-13720.html)
- [CVE-2019-1458](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-1458.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.pt-BR.md) · [Próximo post →](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md)
