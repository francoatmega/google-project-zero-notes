# 218 · The Windows Registry Adventure #1: Introduction and research results

> **Windows Registry Adventure #1: introdução e resultados**

🇺🇸 [Read in English](218-2024-04-the-windows-registry-adventure-1.md)

| | |
|---|---|
| **Data** | 2024-04-18 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~9 min (2018 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `registry`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-34707](https://www.cve.org/CVERecord?id=CVE-2022-34707), [CVE-2022-34708](https://www.cve.org/CVERecord?id=CVE-2022-34708), [CVE-2022-35768](https://www.cve.org/CVERecord?id=CVE-2022-35768), [CVE-2022-37956](https://www.cve.org/CVERecord?id=CVE-2022-37956), [CVE-2022-37988](https://www.cve.org/CVERecord?id=CVE-2022-37988), [CVE-2022-37990](https://www.cve.org/CVERecord?id=CVE-2022-37990), [CVE-2022-38037](https://www.cve.org/CVERecord?id=CVE-2022-38037), [CVE-2023-23420](https://www.cve.org/CVERecord?id=CVE-2023-23420) |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 1 de 8 · [próxima parte](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/04/the-windows-registry-adventure-1.html |

## Resumo

Jurczyk audita o Registro do Windows por 20 meses: 39 boletins / 50+ CVEs de EoP local; introdução, motivação (fuzzer Bochs) e explorabilidade.

## Checklist de estudo

- [ ] Registry como superfície de kernel
- [ ] Classes de bugs encontradas
- [ ] Explorabilidade

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 054 Um ano de fuzzing de fontes #2 - técnicas](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md "Um ano de fuzzing de fontes #2 - técnicas")

## Leia depois (posts posteriores que citam este)

- [🔴 236 Windows Registry Adventure #8: exploração de memory corruption em hives](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.pt-BR.md "Windows Registry Adventure #8: exploração de memory corruption em hives")

<details><summary>Seções do post original</summary>

- Research results
- Exploitability

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Slides](https://j00ru.vexillium.org/slides/2023/bluehat.pdf)
- [video recording (YouTube)](https://www.youtube.com/watch?v=8mJLe8sZki8)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.pt-BR.md) · [Próximo post →](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md)
