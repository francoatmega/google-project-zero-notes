# MTE As Implemented, Part 2: Mitigation Case Studies

> **MTE na prática, parte 2: estudos de caso de mitigação**

| Campo | Valor |
|---|---|
| Nº | 212 |
| Data | 2023-08-02 |
| Autor | Mark Brand |
| Tamanho | ~1612 palavras (~7 min de leitura) |
| Tags | `ARM`, `MTE`, `Chrome`, `Android` |
| Link | https://projectzero.google/2023/08/mte-as-implemented-part-2-mitigation.html |

## Resumo

Avalia quanto o MTE atrapalharia atacantes em cenários reais: Chrome (JS→renderer, renderer→Mojo), Android (app→Binder, remoto→mensageiro), distinguindo mitigação "dura" vs. probabilística.

## Tópicos para estudar

- [ ] Modelos de ameaça por superfície
- [ ] Mitigação determinística vs. probabilística
- [ ] Impacto em cadeias reais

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Arm a profile architecture 2018 developments armv85a](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-a-profile-architecture-2018-developments-armv85a)
- [Retrofitting temporal memory safety on c](https://security.googleblog.com/2022/05/retrofitting-temporal-memory-safety-on-c.html)


## Posts do Project Zero citados neste post

- [211 — MTE As Implemented, Part 1: Implementation Testing](211-2023-08-mte-as-implemented-part-1.md)
- [213 — MTE As Implemented, Part 3: The Kernel](213-2023-08-mte-as-implemented-part-3-kernel.md)

---
[⬅ Voltar ao índice](../../README.md)
