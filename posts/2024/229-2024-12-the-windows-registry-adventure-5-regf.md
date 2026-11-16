# The Windows Registry Adventure #5: The regf file format

> **Windows Registry Adventure #5: formato regf**

| Campo | Valor |
|---|---|
| Nº | 229 |
| Data | 2024-12-19 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~21232 palavras (~92 min de leitura) |
| Tags | `Windows`, `registry`, `formato binário` |
| Link | https://projectzero.google/2024/12/the-windows-registry-adventure-5-regf.html |

## Resumo

Descrição detalhada do formato regf (base block, bins, cells, keys, values, security descriptors), que representa a árvore tanto em disco quanto em memória.

## Tópicos para estudar

- [ ] Base block e checksum
- [ ] Bins e cells
- [ ] Estruturas de keys/values

<details><summary>Seções do post original</summary>

- The hive structure: header, bins and cells
- Base block
- Sequence1, Sequence2
- Major, Minor
- RootCell
- Length
- Flags
- LastReorganizeTime
- CheckSum
- Other fields
- Bins
- Cells
- Cell indexes
- Cell types
- Overview of cell types
- Deep dive into each cell type
- Key nodes
- Link nodes
- Subkey indexes
- Security descriptors
- Key values and value lists
- The hive loading and sanitization process
- Self-healing properties
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Containerized registry hives in Windows](https://dfir.ru/2020/08/15/containerized-registry-hives-in-windows/)
- [What is the terminology for describing the various parts of the registry?](https://devblogs.microsoft.com/oldnewthing/20090204-00/?p=19263)
- [Syskey and sam](https://moyix.blogspot.com/2008/02/syskey-and-sam.html)
- [The uppercased hell](https://dfir.ru/2021/10/15/the-uppercased-hell/)


## Posts do Project Zero citados neste post

- [219 — The Windows Registry Adventure #2: A brief history of the feature](219-2024-04-the-windows-registry-adventure-2.md)
- [222 — The Windows Registry Adventure #3: Learning resources](222-2024-06-the-windows-registry-adventure-3.md)
- [224 — The Windows Registry Adventure #4: Hives and the registry layout](224-2024-10-the-windows-registry-adventure-4-hives.md)

---
[⬅ Voltar ao índice](../../README.md)
