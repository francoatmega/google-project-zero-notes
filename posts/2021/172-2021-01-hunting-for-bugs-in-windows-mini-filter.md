# Hunting for Bugs in Windows Mini-Filter Drivers

> **Caçando bugs em mini-filter drivers do Windows**

| Campo | Valor |
|---|---|
| Nº | 172 |
| Data | 2021-01-14 |
| Autor | James Forshaw |
| Tamanho | ~8583 palavras (~37 min de leitura) |
| Tags | `Windows`, `drivers`, `filesystem`, `mini-filter` |
| Link | https://projectzero.google/2021/01/hunting-for-bugs-in-windows-mini-filter.html |

## Resumo

Guia de Forshaw sobre Filter Manager e mini-filters: registro, callbacks de IO, formas de tratar requisições e classes de bugs comuns, com exemplos.

## Tópicos para estudar

- [ ] Filter Manager e altitudes
- [ ] Callbacks pre/post operation
- [ ] Classes de bugs em filtros de FS
- [ ] Ferramentas para enumerar filtros

<details><summary>Seções do post original</summary>

- Filter Driver Implementation
- The Filter Manager and Mini-Filters
- Mini-Filter Registration
- Mini-Filter IO Request Operation Callbacks
- Handling IO Requests
- Pass the IO request unmodified
- Modify the IO request
- Modify the IO request response
- Complete the IO request with a success result
- Complete the IO request with an error result.
- Pass the IO request to a different file or device stack
- Mini-Filter Communication
- Device Object
- Filter Communication Ports
- Filter Callbacks
- Reparse Points
- Security Bug Classes
- Common and garden variety memory safety hazards
- Ignoring the RequestorMode Value
- Incorrect RequestorMode Check.
- Driver and Kernel IO Operation Mismatch
- Altitude sickness.
- Concurrency and Reentrancy
- Incorrect Forwarding of IO Operations
- Summary

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [video (YouTube)](https://www.youtube.com/watch?v=puNkbSTQtXY)
- [Reverse Engineering and Bug Hunting On KMDF Drivers](https://ioactive.com/wp-content/uploads/2018/09/Reverse_Engineering_and_Bug_Hunting_On_KMDF_Drivers.pdf)


## Posts do Project Zero citados neste post

- [073 — Windows Exploitation Tricks: Arbitrary Directory Creation to Arbitrary File Read](../2017/073-2017-08-windows-exploitation-tricks-arbitrary.md)
- [108 — Windows Kernel Logic Bug Class: Access Mode Mismatch in IO Manager](../2019/108-2019-03-windows-kernel-logic-bug-class-access.md)

---
[⬅ Voltar ao índice](../../README.md)
