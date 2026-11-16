# From Chrome renderer code exec to kernel with MSG_OOB

> **Do renderer do Chrome ao kernel com MSG_OOB**

| Campo | Valor |
|---|---|
| Nº | 238 |
| Data | 2025-08-08 |
| Autor | Jann Horn |
| Tamanho | ~8208 palavras (~36 min de leitura) |
| Tags | `Linux kernel`, `Chrome`, `sandbox`, `UNIX sockets` |
| Link | https://projectzero.google/2025/08/from-chrome-renderer-code-exec-to-kernel.html |

## Resumo

Jann Horn acha CVE-2025-38236 em MSG_OOB de sockets UNIX (Linux ≥6.9), alcançável do sandbox do Chrome, e escreve exploit do renderer até o kernel.

## Tópicos para estudar

- [ ] MSG_OOB em UNIX stream sockets
- [ ] Primitivas de leitura/escrita
- [ ] Estado per-cpu
- [ ] Redução de superfície do sandbox

<details><summary>Seções do post original</summary>

- Introduction
- Backstory: The feature
- Backstory: The bug, and what led to it
- The initial primitive
- My exploit for this issue
- Discarded strategy for using the write primitive: Pointer increment
- Overall strategy
- Dealing with per-cpu state
- Setting up the read primitive - mostly boring spraying
- Properties of the read primitive
- Locating the kernel image
- Using the read primitive to observe allocator state and other things
- Finding a reallocation target: The magic of CONFIG_RANDOMIZE_KSTACK_OFFSET
- Reallocating a SLUB page as a stack page, with arb-read assistance
- Remaining prerequisites for using the write primitive
- Selecting an OOB overwrite target
- Detecting pipe_write() stack depth
- Letting the reads in the increment primitive see the right data
- Slowing down copy_from_iter()
- Page table control
- Takeaway: Chrome sandbox attack surface
- Takeaway: Esoteric kernel features in core interfaces are an issue for browser sandboxes
- Takeaway: probabilistic mitigations against attackers with arbitrary read
- Takeaway: syzkaller fuzzing and complex data structures
- Takeaway: copy_from_user() delays don’t require FUSE or userfaultfd

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [LSSEU2019 Exploiting race conditions on Linux](https://static.sched.com/hosted_files/lsseu2019/04/LSSEU2019%20-%20Exploiting%20race%20conditions%20on%20Linux.pdf)


## Posts do Project Zero citados neste post

- [051 — Exploiting Recursion in the Linux Kernel](../2016/051-2016-06-exploiting-recursion-in-linux-kernel.md)
- [185 — How a simple Linux kernel memory corruption bug can lead to complete system compromise](../2021/185-2021-10-how-simple-linux-kernel-memory.md)
- [206 — Exploiting CVE-2022-42703 - Bringing back the stack attack](../2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md)

---
[⬅ Voltar ao índice](../../README.md)
