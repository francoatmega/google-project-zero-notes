# 182 · An EPYC escape: Case-study of a KVM breakout

🇧🇷 [Leia em português](182-2021-06-an-epyc-escape-case-study-of-kvm.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-06-29 |
| **Author** | Felix Wilhelm |
| **Reading time** | ~28 min (6414 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Linux](../../TOPICS.md#platforms-linux) |
| **Components** | [Hypervisor / VM](../../TOPICS.md#components-hypervisor) |
| **Bug classes** | [Race condition / TOCTOU](../../TOPICS.md#bug_classes-race-condition), [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [VM escape](../../TOPICS.md#techniques-vm-escape), [ROP / JOP](../../TOPICS.md#techniques-rop) |
| **Keywords** | `kvm`, `amd-svm`, `vmcb`, `nested-virtualisation` |
| **CVEs** | [CVE-2021-29657](https://www.cve.org/CVERecord?id=CVE-2021-29657) |
| **Original post** | https://projectzero.google/2021/06/an-epyc-escape-case-study-of-kvm.html |

## Summary

Felix Wilhelm exploits a bug in KVM's AMD (SVM) nested virtualisation to escape the guest and run code on the host.

## Study checklist

- [ ] KVM and nested virtualisation
- [ ] AMD SVM / VMCB
- [ ] TOCTOU in the hypervisor

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [pwn.college](https://pwn.college/) — Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. <sub>course · beginner</sub>
- [pwnable.kr](http://pwnable.kr/) — Always-on wargame with pwn challenges from toddler's bottle to hacker's secret. <sub>CTF / wargame · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

<details><summary>Sections of the original post</summary>

- Introduction
- KVM
- The Bug
- The Exploit
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [AMD64 Architecture Programmer’s Manual, Volume 2: System Programming Chapter 15](https://www.amd.com/system/files/TechDocs/24593.pdf)
- [BIOS and Kernel Developer’s Guide](https://www.amd.com/system/files/TechDocs/52740_16h_Models_30h-3Fh_BKDG.pdf)

**Blog post / write-up**

- [AMD IBS Toolkit](https://github.com/jlgreathouse/AMD_IBS_Toolkit)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/181-2021-05-fuzzing-ios-code-on-macos-at-native.md) · [Next post →](../../posts/2021/183-2021-08-understanding-network-access-windows-app.md)
