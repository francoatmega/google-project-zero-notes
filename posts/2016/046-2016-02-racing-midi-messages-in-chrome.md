# Racing MIDI messages in Chrome

> **Corrida em mensagens MIDI no Chrome**

| Campo | Valor |
|---|---|
| Nº | 046 |
| Data | 2016-02-04 |
| Autor | Oliver Chang |
| Tamanho | ~2308 palavras (~10 min de leitura) |
| Tags | `Chrome`, `UAF`, `race condition`, `IPC` |
| Link | https://projectzero.google/2016/02/racing-midi-messages-in-chrome.html |

## Resumo

Guest post de Oliver Chang sobre um use-after-free no processo browser do Chrome (Linux, Chrome OS, OS X) disparável diretamente da web, sem comprometer o renderer, encontrado em um bug bash de IPC. Mostra como sobrescrever o ponteiro de vtable.

## Tópicos para estudar

- [ ] Web MIDI e sua implementação no browser process
- [ ] Race conditions entre threads levando a UAF
- [ ] Explorar o browser process direto da web
- [ ] Sobrescrita de vtable pointer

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

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)


---
[⬅ Voltar ao índice](../../README.md)
