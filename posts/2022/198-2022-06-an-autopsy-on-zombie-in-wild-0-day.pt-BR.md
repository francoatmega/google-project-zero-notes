# 198 · An Autopsy on a Zombie In-the-Wild 0-day

> **Autópsia de um 0-day zumbi**

🇺🇸 [Read in English](198-2022-06-an-autopsy-on-zombie-in-wild-0-day.md)

| | |
|---|---|
| **Data** | 2022-06-14 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~11 min (2449 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis), [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `webkit`, `regression`, `zombie-bug` |
| **CVEs** | [CVE-2022-22600](https://www.cve.org/CVERecord?id=CVE-2022-22600), [CVE-2022-22620](https://www.cve.org/CVERecord?id=CVE-2022-22620) |
| **Post original** | https://projectzero.google/2022/06/an-autopsy-on-zombie-in-wild-0-day.html |

## Resumo

Análise de um 0-day ITW cujo bug era um patch revertido/incompleto de vulnerabilidade anterior.

## Checklist de estudo

- [ ] Regressões
- [ ] Root cause e variant analysis

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md "Déjà vu-lnerability")

## Leia depois (posts posteriores que citam este)

- [🟢 200 0-days ITW de 2022... até agora](../../posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.pt-BR.md "0-days ITW de 2022... até agora")

<details><summary>Seções do post original</summary>

- Getting Started
- The Previous Life
- The Autopsy
- The Zombie
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Blink rendering engine for chromium](https://blog.chromium.org/2013/04/blink-rendering-engine-for-chromium.html)

**RCA / material do Project Zero**

- [CVE-2022-22620](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-22620.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/197-2022-05-release-of-technical-report-into-amd.pt-BR.md) · [Próximo post →](../../posts/2022/199-2022-06-curious-case-carrier-app.pt-BR.md)
