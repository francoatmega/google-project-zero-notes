# The Windows Registry Adventure #6: Kernel-mode objects

> **Windows Registry Adventure #6: objetos de kernel**

| Campo | Valor |
|---|---|
| Nº | 233 |
| Data | 2025-04-16 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~18172 palavras (~79 min de leitura) |
| Tags | `Windows`, `registry`, `kernel structures` |
| Link | https://projectzero.google/2025/04/the-windows-registry-adventure-6-kernel.html |

## Resumo

Estruturas de kernel do Registro (_HHIVE, _CMHIVE, KCB etc.), locks, dirty blocks e logs.

## Tópicos para estudar

- [ ] _HHIVE/_CMHIVE
- [ ] Key control blocks
- [ ] Sincronização

<details><summary>Seções do post original</summary>

- Hive structures
- _HHIVE structure overview
- Signature
- Function pointers
- Hive load failure information
- Base block
- Synchronization locks
- Dirty blocks information
- Hive flags
- Log file information
- Hive version
- View map
- Cell maps
- _CMHIVE structure overview
- Key structures
- Key body
- Key control block
- Reference count
- Basic key information
- Cached data from the key node
- Extended flags
- Key body list
- KCB lock
- Transacted state
- Layered key state

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)

**Blog post / Write-up**

- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [Locking your registry keys for fun and](https://www.tiraniddo.dev/2017/07/locking-your-registry-keys-for-fun-and.html)


## Posts do Project Zero citados neste post

- [219 — The Windows Registry Adventure #2: A brief history of the feature](../2024/219-2024-04-the-windows-registry-adventure-2.md)
- [224 — The Windows Registry Adventure #4: Hives and the registry layout](../2024/224-2024-10-the-windows-registry-adventure-4-hives.md)
- [229 — The Windows Registry Adventure #5: The regf file format](../2024/229-2024-12-the-windows-registry-adventure-5-regf.md)

---
[⬅ Voltar ao índice](../../README.md)
