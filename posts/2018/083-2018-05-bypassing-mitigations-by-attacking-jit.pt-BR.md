# 083 · Bypassing Mitigations by Attacking JIT Server in Microsoft Edge

> **Bypass de mitigações atacando o JIT Server no Edge**

🇺🇸 [Read in English](083-2018-05-bypassing-mitigations-by-attacking-jit.md)

| | |
|---|---|
| **Data** | 2018-05-10 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~1 min (244 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `edge`, `acg`, `out-of-process-jit` |
| **Post original** | https://projectzero.google/2018/05/bypassing-mitigations-by-attacking-jit.html |

## Resumo

Com o ACG o Edge moveu o JIT para outro processo; Ivan Fratric mostra como atacar esse servidor JIT para burlar a mitigação (post curto + whitepaper).

## Checklist de estudo

- [ ] Arbitrary Code Guard (ACG)
- [ ] Out-of-process JIT
- [ ] Bypass de mitigações

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

## Referências externas citadas

**Paper / PDF**

- [JIT Server whitepaper](https://github.com/google/p0tools/blob/master/JITServer/JIT-Server-whitepaper.pdf)

**Blog post / write-up**

- [Arbitrary Code Guard (ACG)](https://blogs.windows.com/msedgedev/2017/02/23/mitigating-arbitrary-native-code-execution/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/082-2018-04-windows-exploitation-tricks-exploiting.pt-BR.md) · [Próximo post →](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.pt-BR.md)
