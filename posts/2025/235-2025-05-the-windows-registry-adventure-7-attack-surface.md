# The Windows Registry Adventure #7: Attack surface analysis

> **Windows Registry Adventure #7: superfície de ataque**

| Campo | Valor |
|---|---|
| Nº | 235 |
| Data | 2025-05-23 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~25143 palavras (~109 min de leitura) |
| Tags | `Windows`, `registry`, `bug classes` |
| Link | https://projectzero.google/2025/05/the-windows-registry-adventure-7-attack-surface.html |

## Resumo

Propriedades de segurança e superfície do Registro: refcount manual, self-healing, OOM, sucesso parcial, complexidade e pontos de entrada.

## Tópicos para estudar

- [ ] Classes de bugs recorrentes
- [ ] Pontos de entrada (hive loading, syscalls)

<details><summary>Seções do post original</summary>

- Security properties
- Broad range of bug classes
- Manual reference counting
- Aggressive self-healing and recovery
- Unclear boundaries between hard and conventional format requirements
- Susceptibility to mishandling OOM conditions
- Susceptibility to mishandling partial successes
- Overall complexity introduced over time
- Entry points
- Hive loading
- App hives
- User hives and Mandatory User Profiles
- Log file parsing: .LOG/.LOG1/.LOG2
- Log file parsing: KTM logs
- Direct registry operations through standard syscalls
- Incorporating advanced features
- Predefined keys and symbolic links
- Registry virtualization
- Transactions
- Layered keys
- Alternative registry attack targets
- Drivers implementing registry callbacks
- Privileged registry clients: programs and drivers
- Vulnerability primitives
- Pool memory corruption

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)
- [Case study of recent Windows vulnerabilities](https://j00ru.vexillium.org/slides/2010/confidence.pdf)

**Blog post / Write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Diagnosing why you cannot create a stable subkey under a volatile parent key](https://devblogs.microsoft.com/oldnewthing/20170525-00/?p=96225)


## Posts do Project Zero citados neste post

- [084 — Detecting Kernel Memory Disclosure – Whitepaper](../2018/084-2018-06-detecting-kernel-memory-disclosure.md)
- [178 — Who Contains the Containers?](../2021/178-2021-04-who-contains-containers.md)
- [219 — The Windows Registry Adventure #2: A brief history of the feature](../2024/219-2024-04-the-windows-registry-adventure-2.md)
- [224 — The Windows Registry Adventure #4: Hives and the registry layout](../2024/224-2024-10-the-windows-registry-adventure-4-hives.md)
- [229 — The Windows Registry Adventure #5: The regf file format](../2024/229-2024-12-the-windows-registry-adventure-5-regf.md)
- [233 — The Windows Registry Adventure #6: Kernel-mode objects](233-2025-04-the-windows-registry-adventure-6-kernel.md)

---
[⬅ Voltar ao índice](../../README.md)
