# Breaking the Sound Barrier, Part II: Exploiting CVE-2024-54529

> **Breaking the Sound Barrier II: explorando CVE-2024-54529**

| Campo | Valor |
|---|---|
| Nº | 249 |
| Data | 2026-01-30 |
| Autor | Dillon Franke, Google Information Security Engineering, 20% time on Project Zero |
| Tamanho | ~2887 palavras (~13 min de leitura) |
| Tags | `macOS`, `CoreAudio`, `type confusion`, `exploit` |
| Link | https://projectzero.google/2026/01/sound-barrier-2.html |

## Resumo

Exploração da type confusion no coreaudiod: forçar OOB reads, memória não inicializada e heap feng shui com property lists.

## Tópicos para estudar

- [ ] Type confusion em CoreFoundation
- [ ] Heap feng shui com plists
- [ ] Ferramentas de exploração no macOS

<details><summary>Seções do post original</summary>

- The Vulnerability: A Quick Recap
- Understanding the Objective
- Initial Exploitation Attempts and the CFString Hurdle
- Tools of the Trade
- Forcing Out-of-Bounds Reads on the Heap
- A Glimmer of Hope: Uninitialized Memory in the ngne Object
- The Tricky Constraint
- A New Exploitation Strategy
- Heap Feng Shui with Property Lists
- Freeing the Data
- Reusing the Freed Data in an ngne Object
- A New Hope: Startup ngne Objects
- Loading Into Memory on Startup
- Updated Exploitation Strategy
- Validating the Approach
- Building the ROP Chain
- Demo
- Conclusion

</details>

## Posts do Project Zero citados neste post

- [234 — Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages](../2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md)

---
[⬅ Voltar ao índice](../../README.md)
