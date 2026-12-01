# 193 · FORCEDENTRY: Sandbox Escape

> **FORCEDENTRY: sandbox escape**

🇺🇸 [Read in English](193-2022-03-forcedentry-sandbox-escape.md)

| | |
|---|---|
| **Data** | 2022-03-31 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~14 min (3215 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `forcedentry`, `nso`, `nspredicate`, `nsexpression`, `nsxpc` |
| **Série** | [FORCEDENTRY (exploit de iMessage da NSO)](../../README.pt-BR.md#series-forcedentry) — parte 2 de 2 · ← [parte anterior](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md) |
| **Post original** | https://projectzero.google/2022/03/forcedentry-sandbox-escape.html |

## Resumo

Segunda parte: escape do sandbox via NSPredicate/NSExpression e NSXPC, permitindo avaliar código arbitrário em processo fora do IMTranscoderAgent.

## Checklist de estudo

- [ ] NSPredicate/NSExpression como linguagem
- [ ] NSXPC
- [ ] Lógica em vez de memory corruption

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>
- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 113 Superfície de ataque totalmente remota do iPhone](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md "Superfície de ataque totalmente remota do iPhone")
- [🔴 133 iPhone remoto parte 3: da memory corruption ao JavaScript](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md "iPhone remoto parte 3: da memory corruption ao JavaScript")
- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")

## Leia depois (posts posteriores que citam este)

- [🟢 196 The More You Know... 0-days ITW em 2021](../../posts/2022/196-2022-04-the-more-you-know-more-you-know-you.pt-BR.md "The More You Know... 0-days ITW em 2021")
- [🔴 199 A curiosa história de um Carrier.app falso](../../posts/2022/199-2022-06-curious-case-carrier-app.pt-BR.md "A curiosa história de um Carrier.app falso")
- [🔴 216 Exploit ITW iOS: WebContent → processo GPU](../../posts/2023/216-2023-10-an-analysis-of-an-in-the-wild-ios-safari-sandbox-escape.pt-BR.md "Exploit ITW iOS: WebContent → processo GPU")
- [🔴 232 Blasting Past WebP (BLASTPASS)](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md "Blasting Past WebP (BLASTPASS)")

<details><summary>Seções do post original</summary>

- An observation
- NSExpression NSPredicate NSExpression
- A tale of two parts
- Covering tracks
- NSXPC
- Grep to the rescue
- Parsing vs Evaluation
- Old techniques, new tricks
- Finding a voice
- Predicated Sections
- Payload 2
- Expression 1
- Expression 2
- Expression 3
- Expression 4
- Expression 5
- Expression 6
- End of the line
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Login summer19 03 serebryany](https://www.usenix.org/system/files/login/articles/login_summer19_03_serebryany.pdf)

**Blog post / write-up**

- [See no eval runtime code execution objc](https://blog.chichou.me/2021/01/16/see-no-eval-runtime-code-execution-objc/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2022/192-2022-03-racing-against-clock-hitting-tiny.pt-BR.md) · [Próximo post →](../../posts/2022/194-2022-04-cve-2021-30737-xerubs-2021-ios-asn1.pt-BR.md)
