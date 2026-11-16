# Driving forward in Android drivers

> **Avançando em drivers Android**

| Campo | Valor |
|---|---|
| Nº | 220 |
| Data | 2024-06-13 |
| Autor | Seth Jenkins |
| Tamanho | ~5283 palavras (~23 min de leitura) |
| Tags | `Android`, `drivers`, `MediaTek`, `kernel` |
| Link | https://projectzero.google/2024/06/driving-forward-in-android-drivers.html |

## Resumo

Seth Jenkins enumera drivers acessíveis por apps em dispositivos Android (MediaTek), encontra bugs (JPEG accelerator, GED) e mostra técnicas de exploração até root.

## Tópicos para estudar

- [ ] Enumerar drivers acessíveis (SELinux)
- [ ] Bugs em drivers de vendor
- [ ] R/W arbitrário e root

<details><summary>Seções do post original</summary>

- Introduction
- Driver Enumeration: Not as Easy as it Looks
- MediaTek JPEG Decoding Accelerator
- The Journey to root
- Some Other Novel Exploitation Technique
- The GED driver
- Achieving arbitrary read
- Achieving arbitrary write
- Getting a root shell
- Conclusion
- Resources

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Year in Review of ZeroDays](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Year_in_Review_of_ZeroDays.pdf)

**Talk / Slides / Vídeo**

- [Shmoocon2024 SethJenkins Driving Forward in Android Drivers.mp4](https://archive.org/details/shmoocon2024/Shmoocon2024-SethJenkins-Driving_Forward_in_Android_Drivers.mp4)

**Blog post / Write-up**

- [C compilers often throw away writes to objects that are about to be freed](https://www.cryptologie.net/article/419/zeroing-memory-compiler-optimizations-and-memset_s/)

**Root Cause Analysis / material do próprio PZ**

- [CVE 2022 22265](https://googleprojectzero.github.io/0days-in-the-wild//0day-RCAs/2022/CVE-2022-22265.html)


## Posts do Project Zero citados neste post

- [215 — Analyzing a Modern In-the-wild Android Exploit](../2023/215-2023-09-analyzing-modern-in-wild-android-exploit.md)

---
[⬅ Voltar ao índice](../../README.md)
