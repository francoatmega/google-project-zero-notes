# 209 · Multiple Internet to Baseband Remote Code Execution Vulnerabilities in Exynos Modems

> **RCE Internet → baseband em modems Exynos**

🇺🇸 [Read in English](209-2023-03-multiple-internet-to-baseband-remote-rce.md)

| | |
|---|---|
| **Data** | 2023-03-16 |
| **Autor** | Tim Willis |
| **Tempo de leitura** | ~3 min (762 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Firmware, TEE e baseband](../../TOPICS.pt-BR.md#components-firmware), [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click) |
| **Palavras-chave** | `exynos`, `baseband`, `modem`, `samsung`, `withheld-details` |
| **CVEs** | [CVE-2023-24033](https://www.cve.org/CVERecord?id=CVE-2023-24033), [CVE-2023-26072](https://www.cve.org/CVERecord?id=CVE-2023-26072), [CVE-2023-26073](https://www.cve.org/CVERecord?id=CVE-2023-26073), [CVE-2023-26074](https://www.cve.org/CVERecord?id=CVE-2023-26074), [CVE-2023-26075](https://www.cve.org/CVERecord?id=CVE-2023-26075), [CVE-2023-26496](https://www.cve.org/CVERecord?id=CVE-2023-26496), [CVE-2023-26497](https://www.cve.org/CVERecord?id=CVE-2023-26497), [CVE-2023-26498](https://www.cve.org/CVERecord?id=CVE-2023-26498) |
| **Post original** | https://projectzero.google/2023/03/multiple-internet-to-baseband-remote-rce.html |

## Resumo

18 vulnerabilidades em modems Exynos, quatro permitindo RCE remoto apenas com número de telefone; detalhes retidos.

## Checklist de estudo

- [ ] Baseband como superfície
- [ ] Disclosure com retenção

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) — Framework em C para patchear firmware de chips Wi-Fi Broadcom — prática com o firmware atacado em Over The Air. <sub>ferramenta · avançado</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

<details><summary>Seções do post original</summary>

- Affected devices
- Patch timelines
- Four vulnerabilities being withheld from disclosure
- Related vulnerabilities not being withheld
- Changelog

</details>

## Referências externas citadas

**Blog post / write-up**

- [Samsung Semiconductor's advisories](https://semiconductor.samsung.com/support/quality-support/product-security-updates/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/208-2023-01-exploiting-null-dereferences-in-linux.pt-BR.md) · [Próximo post →](../../posts/2023/210-2023-04-technical-report-into-intel-tdx.pt-BR.md)
