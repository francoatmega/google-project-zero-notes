# 081 · Reading privileged memory with a side-channel

> **Lendo memória privilegiada com side-channel (Spectre/Meltdown)**

🇺🇸 [Read in English](081-2018-01-reading-privileged-memory-with-side.md)

| | |
|---|---|
| **Data** | 2018-01-03 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~37 min (8448 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi), [Hardware / CPU](../../TOPICS.pt-BR.md#platforms-hardware) |
| **Componentes** | [Microarquitetura de CPU](../../TOPICS.pt-BR.md#components-cpu), [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Hipervisor / VM](../../TOPICS.pt-BR.md#components-hypervisor) |
| **Classes de bug** | [Side channel / bug de hardware](../../TOPICS.pt-BR.md#bug_classes-side-channel) |
| **Técnicas** | [Execução especulativa](../../TOPICS.pt-BR.md#techniques-speculative-execution) |
| **Palavras-chave** | `spectre`, `meltdown`, `cache-timing`, `branch-predictor`, `kvm` |
| **CVEs** | [CVE-2017-5715](https://www.cve.org/CVERecord?id=CVE-2017-5715), [CVE-2017-5753](https://www.cve.org/CVERecord?id=CVE-2017-5753), [CVE-2017-5754](https://www.cve.org/CVERecord?id=CVE-2017-5754) |
| **Post original** | https://projectzero.google/2018/01/reading-privileged-memory-with-side.html |

## Resumo

Post de divulgação de Spectre (v1 bounds check bypass, v2 branch target injection) e Meltdown (v3, rogue data cache load) por Jann Horn, com detalhes de microarquitetura e exploits contra kernel/KVM.

## Checklist de estudo

- [ ] Execução especulativa e cache timing
- [ ] Variante 1: bounds check bypass
- [ ] Variante 2: branch target injection / BTB
- [ ] Variante 3: leitura de kernel (Meltdown)
- [ ] Internals do branch predictor Haswell

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [SafeSide (Google)](https://github.com/google/safeside) — Demonstrações pequenas e executáveis de vazamentos por execução especulativa no estilo Spectre. <sub>lab · intermediário</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — Os papers originais de Meltdown e Spectre, FAQ e links para PoCs. <sub>leitura · avançado</sub>
- [rowhammer-test (Google)](https://github.com/google/rowhammer-test) — O programa original usado para testar se máquinas sofrem bit flips por rowhammer. <sub>lab · intermediário</sub>

<details><summary>Seções do post original</summary>

- Tested Processors
- Glossary
- Variant 1: Bounds check bypass
- Theoretical explanation
- Attacking the kernel
- Variant 2: Branch target injection
- Basics
- Haswell branch prediction internals
- Generic predictor
- Indirect call predictor
- Reverse-Engineering Branch Predictor Internals
- Reading host memory from a KVM guest
- Locating the host kernel
- Identifying cache sets
- Locating the host-virtual address of a guest page
- Cache set selection
- Leaking data
- Variant 3: Rogue data cache load
- Ideas for further research
- Leaking without data cache timing
- Other microarchitectures
- Other JIT engines
- More efficient scanning for host-virtual addresses and cache sets
- Dumping the complete BTB state
- Variant 2: Leaking with more efficient gadgets

</details>

## Referências externas citadas

**Paper / PDF**

- [Spectre](https://spectreattack.com/spectre.pdf)
- [Meltdown](https://meltdownattack.com/meltdown.pdf)
- [Intel Optimization Reference Manual](https://www.intel.com/content/dam/www/public/us/en/documents/manuals/64-ia-32-architectures-optimization-manual.pdf)
- [Intel Analysis of Speculative Execution Side Channels](http://newsroom.intel.com/wp-content/uploads/sites/11/2018/01/Intel-Analysis-of-Speculative-Execution-Side-Channels.pdf)
- [agner.org/optimize/microarchitecture.pdf](http://www.agner.org/optimize/microarchitecture.pdf)
- [cs.binghamton.edu/~dima/micro16.pdf](http://www.cs.binghamton.edu/~dima/micro16.pdf)
- [arxiv.org/pdf/1507.06955.pdf](https://arxiv.org/pdf/1507.06955.pdf)
- [sophia.re/thesis.pdf](https://www.sophia.re/thesis.pdf)
- [gruss.cc/files/kaiser.pdf](https://gruss.cc/files/kaiser.pdf)
- [palms.ee.princeton.edu/system/files/SP_vfinal.pdf](http://palms.ee.princeton.edu/system/files/SP_vfinal.pdf)

**Blog post / write-up**

- [Negative result reading kernel memory from user mode](https://cyber.wtf/2017/07/28/negative-result-reading-kernel-memory-from-user-mode/)
- [Bpu part one](https://xania.org/201602/bpu-part-one)
- [Ivb cache replacement](http://blog.stuffedcow.net/2013/01/ivb-cache-replacement/)
- [Linux image 4.9.0 3 amd64 4.9.30 2 deb9u2 amd64.deb](http://snapshot.debian.org/archive/debian/20170701T224614Z/pool/main/l/linux/linux-image-4.9.0-3-amd64_4.9.30-2%2Bdeb9u2_amd64.deb)
- [Avoiding and identifying false sharing among threads](https://software.intel.com/en-us/articles/avoiding-and-identifying-false-sharing-among-threads)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2017/080-2017-12-apacolypse-now-exploiting-windows-10-in.pt-BR.md) · [Próximo post →](../../posts/2018/082-2018-04-windows-exploitation-tricks-exploiting.pt-BR.md)
