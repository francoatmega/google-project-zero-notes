# 169 · In-the-Wild Series: Chrome Infinity Bug

> **Série ITW: Chrome "Infinity Bug"**

🇺🇸 [Read in English](169-2021-01-in-wild-series-chrome-infinity-bug.md)

| | |
|---|---|
| **Data** | 2021-01-12 |
| **Autor** | Sergei Glazunov |
| **Tempo de leitura** | ~19 min (4256 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug de compilador JIT](../../TOPICS.pt-BR.md#bug_classes-jit-bug), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis), [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis) |
| **Palavras-chave** | `v8`, `turbofan`, `induction-variable`, `infinity`, `in-the-wild-series` |
| **CVEs** | [CVE-2019-13764](https://www.cve.org/CVERecord?id=CVE-2019-13764) |
| **Série** | [In-the-Wild Series (watering hole de 2020)](../../README.pt-BR.md#series-itw-series-2020) — parte 3 de 7 · ← [parte anterior](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.pt-BR.md) · [próxima parte](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.pt-BR.md) → |
| **Post original** | https://projectzero.google/2021/01/in-wild-series-chrome-infinity-bug.html |

## Resumo

Bug de análise de induction variable no TurboFan envolvendo Infinity, com três patches sucessivos e as variantes que eles permitiram.

## Checklist de estudo

- [ ] Typer e análise de range
- [ ] Induction variables em loops
- [ ] Patches incompletos

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. <sub>CTF / wargame · avançado</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 110 Virtually Unlimited Memory: escapando do sandbox do Chrome](../../posts/2019/110-2019-04-virtually-unlimited-memory-escaping.pt-BR.md "Virtually Unlimited Memory: escapando do sandbox do Chrome")
- [🔴 168 Série ITW: exploits do Chrome](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.pt-BR.md "Série ITW: exploits do Chrome")

## Leia depois (posts posteriores que citam este)

- [🟢 171 Introdução à série In-the-Wild](../../posts/2021/171-2021-01-introducing-in-wild-series.pt-BR.md "Introdução à série In-the-Wild")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.pt-BR.md "Déjà vu-lnerability")

<details><summary>Seções do post original</summary>

- Brief introduction to typer bugs
- Induction variable analysis
- Exploitation
- Patch 1
- Patch 2
- Patch 3
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [CTFs](https://www.jaybosamiya.com/blog/2019/01/02/krautflare/)
- [Circumventing chromes hardening of typer bugs](https://doar-e.github.io/blog/2019/05/09/circumventing-chromes-hardening-of-typer-bugs/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.pt-BR.md) · [Próximo post →](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.pt-BR.md)
