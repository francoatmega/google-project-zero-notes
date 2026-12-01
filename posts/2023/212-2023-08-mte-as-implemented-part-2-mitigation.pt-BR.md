# 212 · MTE As Implemented, Part 2: Mitigation Case Studies

> **MTE na prática, parte 2: estudos de caso de mitigação**

🇺🇸 [Read in English](212-2023-08-mte-as-implemented-part-2-mitigation.md)

| | |
|---|---|
| **Data** | 2023-08-02 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~6 min (1437 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Memory tagging (MTE)](../../TOPICS.pt-BR.md#techniques-mte) |
| **Palavras-chave** | `arm`, `chrome`, `binder`, `mojo`, `mte-as-implemented` |
| **Série** | [MTE As Implemented](../../README.pt-BR.md#series-mte-as-implemented) — parte 2 de 5 · ← [parte anterior](../../posts/2023/211-2023-08-mte-as-implemented-part-1.pt-BR.md) · [próxima parte](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md) → |
| **Post original** | https://projectzero.google/2023/08/mte-as-implemented-part-2-mitigation.html |

## Resumo

Avalia quanto o MTE atrapalharia atacantes em cenários reais: Chrome (JS→renderer, renderer→Mojo), Android (app→Binder, remoto→mensageiro), distinguindo mitigação "dura" vs. probabilística.

## Checklist de estudo

- [ ] Modelos de ameaça por superfície
- [ ] Mitigação determinística vs. probabilística
- [ ] Impacto em cadeias reais

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 211 MTE na prática, parte 1: testes de implementação](../../posts/2023/211-2023-08-mte-as-implemented-part-1.pt-BR.md "MTE na prática, parte 1: testes de implementação")

## Leia depois (posts posteriores que citam este)

- [🔴 213 MTE na prática, parte 3: o kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md "MTE na prática, parte 3: o kernel")
- [🟢 214 Resumo: MTE na prática](../../posts/2023/214-2023-08-summary-mte-as-implemented.pt-BR.md "Resumo: MTE na prática")
- [🟢 217 Primeiro celular com MTE no mercado (Pixel 8)](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.pt-BR.md "Primeiro celular com MTE no mercado (Pixel 8)")

<details><summary>Seções do post original</summary>

- Background
- How much would MTE hurt attackers?
- Chrome: Javascript -> Compromised Renderer
- Chrome: Compromised Renderer -> Mojo IPC Sandbox Escape
- Android: App -> Binder IPC Sandbox Escape
- Android: Remote -> Messaging App
- [1] A hard mitigation that does not provide deterministic protection, but which can be universally bypassed by the attacker "winning" a probabilistic condition, in the case of MTE (with 4 tag bits available, likely with one value reserved) this would probably imply a 1/15 chance of success.
- [2] A hard mitigation that does provide deterministic protection.

</details>

## Referências externas citadas

**Blog post / write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)
- [Retrofitting temporal memory safety on c](https://security.googleblog.com/2022/05/retrofitting-temporal-memory-safety-on-c.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/211-2023-08-mte-as-implemented-part-1.pt-BR.md) · [Próximo post →](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md)
