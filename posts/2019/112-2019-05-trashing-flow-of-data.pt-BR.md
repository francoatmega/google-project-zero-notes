# 112 · Trashing the Flow of Data

> **Trashing the Flow of Data (TurboFan)**

🇺🇸 [Read in English](112-2019-05-trashing-flow-of-data.md)

| | |
|---|---|
| **Data** | 2019-05-10 |
| **Autor** | Stephen Röttger |
| **Tempo de leitura** | ~10 min (2319 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug de compilador JIT](../../TOPICS.pt-BR.md#bug_classes-jit-bug), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `v8`, `turbofan`, `fuzzilli`, `addrof`, `fakeobj` |
| **Post original** | https://projectzero.google/2019/05/trashing-flow-of-data.html |

## Resumo

Bug no compilador TurboFan do V8 (crbug 944062) achado por fuzzing (fuzzilli) e auditoria; explica o erro de análise de fluxo e como obter leak e escrita arbitrária.

## Checklist de estudo

- [ ] Compiladores JIT e otimizações
- [ ] Bugs de tipagem/análise no TurboFan
- [ ] addrof/fakeobj e escrita arbitrária

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. <sub>CTF / wargame · avançado</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli) — Fuzzer coverage-guided de engines JavaScript baseado numa linguagem intermediária (FuzzIL).

## Leia depois (posts posteriores que citam este)

- [🔴 138 Escapando do sandbox do Chrome com RIDL](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.pt-BR.md "Escapando do sandbox do Chrome com RIDL")

<details><summary>Seções do post original</summary>

- The Vulnerability
- Information Leak
- Arbitrary Write
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [v8.dev/blog/trash-talk](https://v8.dev/blog/trash-talk)

**Blog post / write-up**

- [Elements kinds](https://v8.dev/blog/elements-kinds)
- [Exploiting math expm1 v8](https://abiondo.me/2019/01/02/exploiting-math-expm1-v8/#javascript-exploitation-primitives)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.pt-BR.md) · [Próximo post →](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md)
