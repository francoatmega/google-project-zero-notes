# 081 · Reading privileged memory with a side-channel

🇧🇷 [Leia em português](081-2018-01-reading-privileged-memory-with-side.pt-BR.md)

| | |
|---|---|
| **Date** | 2018-01-03 |
| **Author** | Jann Horn |
| **Reading time** | ~37 min (8448 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi), [Hardware / CPU](../../TOPICS.md#platforms-hardware) |
| **Components** | [CPU microarchitecture](../../TOPICS.md#components-cpu), [Kernel](../../TOPICS.md#components-kernel), [Hypervisor / VM](../../TOPICS.md#components-hypervisor) |
| **Bug classes** | [Side channel / hardware bug](../../TOPICS.md#bug_classes-side-channel) |
| **Techniques** | [Speculative execution](../../TOPICS.md#techniques-speculative-execution) |
| **Keywords** | `spectre`, `meltdown`, `cache-timing`, `branch-predictor`, `kvm` |
| **CVEs** | [CVE-2017-5715](https://www.cve.org/CVERecord?id=CVE-2017-5715), [CVE-2017-5753](https://www.cve.org/CVERecord?id=CVE-2017-5753), [CVE-2017-5754](https://www.cve.org/CVERecord?id=CVE-2017-5754) |
| **Original post** | https://projectzero.google/2018/01/reading-privileged-memory-with-side.html |

## Summary

Jann Horn's disclosure post for Spectre (v1 bounds check bypass, v2 branch target injection) and Meltdown (v3, rogue data cache load), with microarchitectural details and exploits against the kernel/KVM.

## Study checklist

- [ ] Speculative execution and cache timing
- [ ] Variant 1: bounds check bypass
- [ ] Variant 2: branch target injection / BTB
- [ ] Variant 3: reading the kernel (Meltdown)
- [ ] Haswell branch predictor internals

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [SafeSide (Google)](https://github.com/google/safeside) — Small, runnable demonstrations of Spectre-style speculative execution leaks. <sub>lab · intermediate</sub>
- [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) — The original Meltdown and Spectre papers, FAQ and links to PoCs. <sub>reading · advanced</sub>
- [rowhammer-test (Google)](https://github.com/google/rowhammer-test) — The original program used to test machines for rowhammer bit flips. <sub>lab · intermediate</sub>

<details><summary>Sections of the original post</summary>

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

## External references cited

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
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2017/080-2017-12-apacolypse-now-exploiting-windows-10-in.md) · [Next post →](../../posts/2018/082-2018-04-windows-exploitation-tricks-exploiting.md)
