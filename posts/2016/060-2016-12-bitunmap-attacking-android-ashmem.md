# BitUnmap: Attacking Android Ashmem

> **BitUnmap: atacando o ashmem do Android**

| Campo | Valor |
|---|---|
| Nº | 060 |
| Data | 2016-12-01 |
| Autor | Gal Beniamini |
| Tamanho | ~4657 palavras (~20 min de leitura) |
| Tags | `Android`, `ashmem`, `shared memory`, `exploit` |
| Link | https://projectzero.google/2016/12/bitunmap-attacking-android-ashmem.html |

## Resumo

Gal Beniamini mostra como suposições falsas sobre o ashmem levam a bug em código de sistema (system_server), com estratégia de exploração incluindo ROP curto e moldagem do address space para evitar bypass de ASLR.

## Tópicos para estudar

- [ ] Ashmem e memória compartilhada no Android
- [ ] Abstrações vazadas como fonte de bugs
- [ ] Escolha de serviço e estrutura alvo
- [ ] ROP e moldagem de address space

<details><summary>Seções do post original</summary>

- One Device to Bind Them
- Sharing (memory) is Caring
- Mismatching Assumptions
- Thinking of an Exploit Strategy
- Finding a Target Service
- Finding a Target Data Structure
- Hanging by a Thread
- A Short ROP Chain
- Bypassing the need to Bypass ASLR
- Shaping the Address Space
- Putting it All Together
- Afterword
- Timeline

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Binder](https://www.nds.rub.de/media/attachments/files/2012/03/binder.pdf)


---
[⬅ Voltar ao índice](../../README.md)
