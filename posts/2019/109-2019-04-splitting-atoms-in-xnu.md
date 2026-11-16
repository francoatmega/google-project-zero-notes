# Splitting atoms in XNU

> **Splitting atoms in XNU**

| Campo | Valor |
|---|---|
| Nº | 109 |
| Data | 2019-04-01 |
| Autor | Ian Beer |
| Tamanho | ~7084 palavras (~31 min de leitura) |
| Tags | `XNU`, `VM`, `TOCTOU`, `PAC`, `sandbox escape` |
| Link | https://projectzero.google/2019/04/splitting-atoms-in-xnu.html |

## Resumo

Bug de locking no subsistema de memória virtual do XNU cria memória compartilhada inesperada, gerando um TOCTOU que vira heap overflow no XPC, usado para escapar do sandbox; inclui discussão de PAC.

## Tópicos para estudar

- [ ] Memória virtual do XNU e vm_map_copy
- [ ] Double fetch / TOCTOU
- [ ] XPC parsing
- [ ] PAC primitives em userspace

<details><summary>Seções do post original</summary>

- TL;DR
- Part I: A virtual memory bug
- What's in your space?
- Copyin'
- Only mostly atomic...
- Overlap
- build-your-own-bug with virtual memory issues
- Part II: Escaping userspace sandboxes with PAC
- unPACking Pointer Authentication Codes
- PAC primitives
- Necessary compromises...
- Exploiting memory corruption in the presence of PAC
- goto 10
- Gadget Collection
- Stealing sock(et)s
- remote space introspection
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [BeVX 2018 Crashing to root](https://bazad.github.io/presentations/beVX-2018-Crashing-to-root.pdf)


## Posts do Project Zero citados neste post

- [105 — Examining Pointer Authentication on the iPhone XS](105-2019-02-examining-pointer-authentication-on.md)

---
[⬅ Voltar ao índice](../../README.md)
