# The quantum state of Linux kernel garbage collection CVE-2021-0920 (Part I)

> **Garbage collection do kernel Linux - CVE-2021-0920 (Parte I)**

| Campo | Valor |
|---|---|
| Nº | 201 |
| Data | 2022-08-10 |
| Autor | Xingyu Jin |
| Tamanho | ~5545 palavras (~24 min de leitura) |
| Tags | `Linux kernel`, `SCM_RIGHTS`, `GC`, `ITW` |
| Link | https://projectzero.google/2022/08/the-quantum-state-of-linux-kernel.html |

## Resumo

Análise do bug de race no garbage collector de sockets Unix (SCM_RIGHTS) explorado ITW em Android.

## Tópicos para estudar

- [ ] SCM_RIGHTS e passagem de fds
- [ ] Inflight counting e GC
- [ ] MSG_PEEK race

<details><summary>Seções do post original</summary>

- Overview of in-the-wild CVE-2021-0920 exploits
- Introduction
- What is SCM_RIGHTS?
- Sending
- Receiving
- Reference Counting and Inflight Counting
- Garbage Collection
- CVE-2021-0920 Root Cause Analysis
- recvmsg without MSG_PEEK flag
- recvmsg with MSG_PEEK flag
- recvmsg Examples
- UAF Scenario
- Patch Analysis
- CVE-2021-0920 was found in 2016
- Patch in 2021
- BUG_ON Added in 2017
- New Garbage Collection Discovered in 2021
- Part I Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Root Cause Analysis / material do próprio PZ**

- [CVE 2021 0920](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2021/CVE-2021-0920.html)


## Posts do Project Zero citados neste post

- [192 — Racing against the clock -- hitting a tiny kernel race window](192-2022-03-racing-against-clock-hitting-tiny.md)

---
[⬅ Voltar ao índice](../../README.md)
