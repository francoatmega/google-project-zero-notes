# An EPYC escape: Case-study of a KVM breakout

> **An EPYC escape: escape de KVM**

| Campo | Valor |
|---|---|
| Nº | 182 |
| Data | 2021-06-29 |
| Autor | Felix Wilhelm |
| Tamanho | ~6673 palavras (~29 min de leitura) |
| Tags | `KVM`, `AMD SVM`, `hypervisor`, `Linux` |
| Link | https://projectzero.google/2021/06/an-epyc-escape-case-study-of-kvm.html |

## Resumo

Felix Wilhelm explora bug na virtualização aninhada de AMD (SVM) do KVM para escapar do guest e executar código no host.

## Tópicos para estudar

- [ ] KVM e nested virtualization
- [ ] AMD SVM / VMCB
- [ ] TOCTOU no hypervisor

<details><summary>Seções do post original</summary>

- Introduction
- KVM
- The Bug
- The Exploit
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [AMD64 Architecture Programmer’s Manual, Volume 2: System Programming Chapter 15](https://www.amd.com/system/files/TechDocs/24593.pdf)
- [BIOS and Kernel Developer’s Guide](https://www.amd.com/system/files/TechDocs/52740_16h_Models_30h-3Fh_BKDG.pdf)

**Blog post / Write-up**

- [AMD IBS Toolkit](https://github.com/jlgreathouse/AMD_IBS_Toolkit)


---
[⬅ Voltar ao índice](../../README.md)
