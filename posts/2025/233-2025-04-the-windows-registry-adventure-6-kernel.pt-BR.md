# 233 · The Windows Registry Adventure #6: Kernel-mode objects

> **Windows Registry Adventure #6: objetos de kernel**

🇺🇸 [Read in English](233-2025-04-the-windows-registry-adventure-6-kernel.md)

| | |
|---|---|
| **Data** | 2025-04-16 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~75 min (17280 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `registry`, `hhive`, `cmhive`, `kcb`, `windows-registry-adventure` |
| **CVEs** | [CVE-2023-21748](https://www.cve.org/CVERecord?id=CVE-2023-21748), [CVE-2023-23420](https://www.cve.org/CVERecord?id=CVE-2023-23420), [CVE-2023-28271](https://www.cve.org/CVERecord?id=CVE-2023-28271), [CVE-2023-36404](https://www.cve.org/CVERecord?id=CVE-2023-36404), [CVE-2024-43452](https://www.cve.org/CVERecord?id=CVE-2024-43452), [CVE-2024-49114](https://www.cve.org/CVERecord?id=CVE-2024-49114) |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 6 de 8 · ← [parte anterior](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md) · [próxima parte](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md) → |
| **Post original** | https://projectzero.google/2025/04/the-windows-registry-adventure-6-kernel.html |

## Resumo

Estruturas de kernel do Registro (_HHIVE, _CMHIVE, KCB etc.), locks, dirty blocks e logs.

## Checklist de estudo

- [ ] _HHIVE/_CMHIVE
- [ ] Key control blocks
- [ ] Sincronização

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

## Leia antes

- [🟢 219 Windows Registry Adventure #2: história do recurso](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md "Windows Registry Adventure #2: história do recurso")
- [🟡 224 Windows Registry Adventure #4: hives e layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md "Windows Registry Adventure #4: hives e layout")
- [🟡 229 Windows Registry Adventure #5: formato regf](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md "Windows Registry Adventure #5: formato regf")

## Leia depois (posts posteriores que citam este)

- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")
- [🔴 236 Windows Registry Adventure #8: exploração de memory corruption em hives](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.pt-BR.md "Windows Registry Adventure #8: exploração de memory corruption em hives")

<details><summary>Seções do post original</summary>

- Hive structures
- _HHIVE structure overview
- Signature
- Function pointers
- Hive load failure information
- Base block
- Synchronization locks
- Dirty blocks information
- Hive flags
- Log file information
- Hive version
- View map
- Cell maps
- _CMHIVE structure overview
- Key structures
- Key body
- Key control block
- Reference count
- Basic key information
- Cached data from the key node
- Extended flags
- Key body list
- KCB lock
- Transacted state
- Layered key state

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)

**Blog post / write-up**

- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [Locking your registry keys for fun and](https://www.tiraniddo.dev/2017/07/locking-your-registry-keys-for-fun-and.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/232-2025-03-blasting-past-webp.pt-BR.md) · [Próximo post →](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md)
