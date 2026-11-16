# Race you to the kernel!

> **Race you to the kernel! (setuid + task ports XNU)**

| Campo | Valor |
|---|---|
| Nº | 049 |
| Data | 2016-03-22 |
| Autor | Ian Beer |
| Tamanho | ~1384 palavras (~6 min de leitura) |
| Tags | `macOS`, `iOS`, `XNU`, `race`, `task port` |
| Link | https://projectzero.google/2016/03/race-you-to-kernel.html |

## Resumo

Corrida no XNU ao executar binário setuid: o task port antigo é invalidado tarde, permitindo manipular a memória de um processo euid 0; estende para obter qualquer entitlement e carregar kext não assinada.

## Tópicos para estudar

- [ ] Task ports e controle de processos no XNU
- [ ] Race window no execve de setuid
- [ ] Entitlements e code signing
- [ ] Patch de kextload

<details><summary>Seções do post original</summary>

- Task Ports
- execve
- Somethings not right there…
- Building a reliable exploit
- Going further: codesigning and entitlements
- Patching kextload

</details>

---
[⬅ Voltar ao índice](../../README.md)
