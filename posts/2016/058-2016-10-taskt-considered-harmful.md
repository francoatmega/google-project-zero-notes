# task_t considered harmful

> **task_t considered harmful**

| Campo | Valor |
|---|---|
| Nº | 058 |
| Data | 2016-10-25 |
| Autor | Ian Beer |
| Tamanho | ~4187 palavras (~18 min de leitura) |
| Tags | `XNU`, `macOS`, `iOS`, `design flaw`, `task port` |
| Link | https://projectzero.google/2016/10/taskt-considered-harmful.html |

## Resumo

Problema de design no núcleo do XNU: ponteiros task_t podem ficar pendentes após execve de binário privilegiado. Ian Beer mostra exploits, as mitigações da Apple e como contorná-las até o refactor do iOS 10.1.

## Tópicos para estudar

- [ ] Mach ports e task_t
- [ ] IOKit e referências a tasks
- [ ] Dangling task pointers após exec
- [ ] Mitigações iterativas e bypasses

<details><summary>Seções do post original</summary>

- Some background on mach ports
- A low-level look at IOKit
- Checking the docs
- Creating a dangling task_t
- A first exploit
- Putting the exploit together
- Stepping back
- XNU’s Neither Unix Nor Mach
- Every task_t pointer is a potential security bug
- On the heap: rewriting the IOSurface exploit
- On the stack: exploiting task_threads
- Mitigations round 2
- Exploiting the 2nd round mitigations
- The final fix

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Changes to xnu mach ipc](https://robert.sesek.com/2014/1/changes_to_xnu_mach_ipc.html)
- [Interprocess communication on ios with mach messages](http://ddeville.me/2015/02/interprocess-communication-on-ios-with-mach-messages)


## Posts do Project Zero citados neste post

- [049 — Race you to the kernel!](049-2016-03-race-you-to-kernel.md)

---
[⬅ Voltar ao índice](../../README.md)
