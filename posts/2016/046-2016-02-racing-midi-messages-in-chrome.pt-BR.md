# 046 · Racing MIDI messages in Chrome

> **Corrida em mensagens MIDI no Chrome**

🇺🇸 [Read in English](046-2016-02-racing-midi-messages-in-chrome.md)

| | |
|---|---|
| **Data** | 2016-02-04 |
| **Autor** | Oliver Chang |
| **Tempo de leitura** | ~10 min (2308 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Vencer race conditions](../../TOPICS.pt-BR.md#techniques-race-winning) |
| **Palavras-chave** | `chrome`, `web-midi`, `browser-process`, `vtable`, `guest-post` |
| **Post original** | https://projectzero.google/2016/02/racing-midi-messages-in-chrome.html |

## Resumo

Guest post de Oliver Chang sobre um use-after-free no processo browser do Chrome (Linux, Chrome OS, OS X) disparável diretamente da web, sem comprometer o renderer, encontrado em um bug bash de IPC. Mostra como sobrescrever o ponteiro de vtable.

## Checklist de estudo

- [ ] Web MIDI e sua implementação no browser process
- [ ] Race conditions entre threads levando a UAF
- [ ] Explorar o browser process direto da web
- [ ] Sobrescrita de vtable pointer

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

<details><summary>Seções do post original</summary>

- Background
- What’s this MIDI thing in my browser?
- The bugs
- Bug #1
- Bug #2
- Patches
- Overwriting the vtable pointer
- start.html
- haq.html
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/045-2016-01-raising-dead.pt-BR.md) · [Próximo post →](../../posts/2016/047-2016-02-the-definitive-guide-on-win32-to-nt.pt-BR.md)
