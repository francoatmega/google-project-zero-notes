# 182 · An EPYC escape: Case-study of a KVM breakout

> **An EPYC escape: escape de KVM**

🇺🇸 [Read in English](182-2021-06-an-epyc-escape-case-study-of-kvm.md)

| | |
|---|---|
| **Data** | 2021-06-29 |
| **Autor** | Felix Wilhelm |
| **Tempo de leitura** | ~28 min (6414 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Linux](../../TOPICS.pt-BR.md#platforms-linux) |
| **Componentes** | [Hipervisor / VM](../../TOPICS.pt-BR.md#components-hypervisor) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de VM](../../TOPICS.pt-BR.md#techniques-vm-escape), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop) |
| **Palavras-chave** | `kvm`, `amd-svm`, `vmcb`, `nested-virtualisation` |
| **CVEs** | [CVE-2021-29657](https://www.cve.org/CVERecord?id=CVE-2021-29657) |
| **Post original** | https://projectzero.google/2021/06/an-epyc-escape-case-study-of-kvm.html |

## Resumo

Felix Wilhelm explora bug na virtualização aninhada de AMD (SVM) do KVM para escapar do guest e executar código no host.

## Checklist de estudo

- [ ] KVM e nested virtualization
- [ ] AMD SVM / VMCB
- [ ] TOCTOU no hypervisor

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [pwnable.kr](http://pwnable.kr/) — Wargame permanente com desafios de pwn do nível iniciante ao muito difícil. <sub>CTF / wargame · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- Introduction
- KVM
- The Bug
- The Exploit
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [AMD64 Architecture Programmer’s Manual, Volume 2: System Programming Chapter 15](https://www.amd.com/system/files/TechDocs/24593.pdf)
- [BIOS and Kernel Developer’s Guide](https://www.amd.com/system/files/TechDocs/52740_16h_Models_30h-3Fh_BKDG.pdf)

**Blog post / write-up**

- [AMD IBS Toolkit](https://github.com/jlgreathouse/AMD_IBS_Toolkit)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/181-2021-05-fuzzing-ios-code-on-macos-at-native.pt-BR.md) · [Próximo post →](../../posts/2021/183-2021-08-understanding-network-access-windows-app.pt-BR.md)
