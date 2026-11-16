# Virtually Unlimited Memory: Escaping the Chrome Sandbox

> **Virtually Unlimited Memory: escapando do sandbox do Chrome**

| Campo | Valor |
|---|---|
| Nº | 110 |
| Data | 2019-04-11 |
| Autor | Mark Brand |
| Tamanho | ~3768 palavras (~16 min de leitura) |
| Tags | `Chrome`, `sandbox escape`, `Mojo`, `full chain` |
| Link | https://projectzero.google/2019/04/virtually-unlimited-memory-escaping.html |

## Resumo

Mark Brand constrói full chain do Chrome: bug de renderer + UAF no browser process via Mojo, com passos de trigger, substituição, info leaks e bypass de ASLR.

## Tópicos para estudar

- [ ] Mojo IPC e interfaces privilegiadas
- [ ] UAF no browser process
- [ ] Info leaks em sequência
- [ ] Full chain renderer → browser

<details><summary>Seções do post original</summary>

- Introduction
- Getting started
- Exploiting the renderer
- Talking to the Browser Process
- The bug
- Step 1: A Trigger
- Step 2: Replacement
- Step 3: Information Leak
- Step 4: Information Leak (round #2)
- Step 5: ASLR Bypass
- Roadmap
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)


---
[⬅ Voltar ao índice](../../README.md)
