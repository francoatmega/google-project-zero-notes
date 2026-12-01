# 144 · How to unc0ver a 0-day in 4 hours or less

> **Como unc0ver um 0-day em 4 horas**

🇺🇸 [Read in English](144-2020-07-how-to-unc0ver-0-day-in-4-hours-or-less.md)

| | |
|---|---|
| **Data** | 2020-07-09 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~10 min (2234 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Double free](../../TOPICS.pt-BR.md#bug_classes-double-free) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering), [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `unc0ver`, `jailbreak`, `regression` |
| **Post original** | https://projectzero.google/2020/07/how-to-unc0ver-0-day-in-4-hours-or-less.html |

## Resumo

Brandon Azad identifica o 0-day usado pelo jailbreak unc0ver (iOS 13.5) em 4 horas apesar da ofuscação, com PoC e histórico de patch (regressão).

## Checklist de estudo

- [ ] Análise rápida de 0-day
- [ ] Diff de comportamento
- [ ] Regressões de patch

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")

<details><summary>Seções do post original</summary>

- Initial identification
- Confirmation and POC
- Patch history
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [LightSpeed, a race for an iOS/macOS sandbox escape](https://www.synacktiv.com/posts/exploit/lightspeed-a-race-for-an-iosmacos-sandbox-escape.html)
- [Return of the ios sandbox escape lightspeeds back in the race](https://www.synacktiv.com/posts/exploit/return-of-the-ios-sandbox-escape-lightspeeds-back-in-the-race.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/143-2020-06-ff-sandbox-escape-cve-2020-12388.pt-BR.md) · [Próximo post →](../../posts/2020/145-2020-07-mms-exploit-part-1-introduction-to-qmage.pt-BR.md)
