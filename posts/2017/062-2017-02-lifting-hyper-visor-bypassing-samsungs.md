# 062 · Lifting the (Hyper) Visor: Bypassing Samsung’s Real-Time Kernel Protection

🇧🇷 [Leia em português](062-2017-02-lifting-hyper-visor-bypassing-samsungs.pt-BR.md)

| | |
|---|---|
| **Date** | 2017-02-08 |
| **Author** | Gal Beniamini |
| **Reading time** | ~25 min (5658 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Hypervisor / VM](../../TOPICS.md#components-hypervisor), [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [KASLR bypass](../../TOPICS.md#techniques-kaslr-bypass), [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `samsung`, `rkp`, `el2`, `stage-2`, `kernel-integrity` |
| **Original post** | https://projectzero.google/2017/02/lifting-hyper-visor-bypassing-samsungs.html |

## Summary

Gal Beniamini analyses Samsung's Real-Time Kernel Protection (an EL2 hypervisor) and shows how to bypass each mitigation: KASLR, loading arbitrary kernel code, EL1 memory protections and stage 2 memory access.

## Study checklist

- [ ] ARM exception levels (EL1/EL2) and hypervisors
- [ ] Kernel integrity monitoring
- [ ] Stage 2 translation
- [ ] Bypasses and design improvements

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. <sub>course · intermediate</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. <sub>reading · advanced</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. <sub>lab · intermediate</sub>

## Read first

- [🔴 060 BitUnmap: Attacking Android Ashmem](../../posts/2016/060-2016-12-bitunmap-attacking-android-ashmem.md "BitUnmap: Attacking Android Ashmem")

## Read next (later posts that cite this one)

- [🔴 068 Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 2)](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.md "Over The Air: Exploiting Broadcom’s Wi-Fi Stack (Part 2)")

<details><summary>Sections of the original post</summary>

- HYP 101
- Mitigation #1 - KASLR
- Mitigation #2 - Loading Arbitrary Kernel Code
- Mitigation #3 - Bypassing EL1 Memory Controls
- Mitigation #4 - Accessing Stage 2 Unmapped Memory
- Design Improvements to RKP

</details>

## External references cited

**Talk / slides / video**

- [Us 16 Fogh Using Undocumented CPU Behaviour To See Into Kernel Mode And Break KASLR In The Process](https://www.blackhat.com/docs/us-16/materials/us-16-Fogh-Using-Undocumented-CPU-Behaviour-To-See-Into-Kernel-Mode-And-Break-KASLR-In-The-Process.pdf)
- [Us 16 Jang Breaking Kernel Address Space Layout Randomization KASLR With Intel TSX wp](https://www.blackhat.com/docs/us-16/materials/us-16-Jang-Breaking-Kernel-Address-Space-Layout-Randomization-KASLR-With-Intel-TSX-wp.pdf)

**Blog post / write-up**

- [RKP documentation](https://www2.samsungknox.com/en/blog/real-time-kernel-protection-rkp)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.md) · [Next post →](../../posts/2017/063-2017-02-attacking-windows-nvidia-driver.md)
