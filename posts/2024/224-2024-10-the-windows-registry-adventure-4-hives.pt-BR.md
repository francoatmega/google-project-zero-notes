# 224 · The Windows Registry Adventure #4: Hives and the registry layout

> **Windows Registry Adventure #4: hives e layout**

🇺🇸 [Read in English](224-2024-10-the-windows-registry-adventure-4-hives.md)

| | |
|---|---|
| **Data** | 2024-10-25 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~40 min (9193 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `registry`, `hives`, `app-hives`, `windows-registry-adventure` |
| **CVEs** | [CVE-2023-35356](https://www.cve.org/CVERecord?id=CVE-2023-35356), [CVE-2023-35633](https://www.cve.org/CVERecord?id=CVE-2023-35633), [CVE-2024-26181](https://www.cve.org/CVERecord?id=CVE-2024-26181) |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 4 de 8 · ← [parte anterior](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md) · [próxima parte](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/10/the-windows-registry-adventure-4-hives.html |

## Resumo

Visão alta e baixa do layout do Registro: hives, lista de hives, mapeamentos de memória, carga de hives, privilégios e mount points.

## Checklist de estudo

- [ ] Hives e root keys
- [ ] Carregamento de hives
- [ ] Mount points e app hives

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>

## Leia antes

- [🟢 219 Windows Registry Adventure #2: história do recurso](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md "Windows Registry Adventure #2: história do recurso")
- [🟢 222 Windows Registry Adventure #3: recursos de estudo](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md "Windows Registry Adventure #3: recursos de estudo")

## Leia depois (posts posteriores que citam este)

- [🟡 229 Windows Registry Adventure #5: formato regf](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md "Windows Registry Adventure #5: formato regf")
- [🔴 233 Windows Registry Adventure #6: objetos de kernel](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md "Windows Registry Adventure #6: objetos de kernel")
- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")

<details><summary>Seções do post original</summary>

- The high-level view
- The low-level view
- Hive files
- The hive list and memory mappings
- Default system hives
- Hive operations
- Loading hives
- Standard hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Application hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Differencing hive loading
- Privileges
- Mount Points
- Flags
- Unloading
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [Windows Internals](https://www.microsoftpressstore.com/store/windows-internals-part-2-9780135462331)
- [The .Default user is not the default user](https://devblogs.microsoft.com/oldnewthing/20070302-00/?p=27783)
- [Silent Exploit Mitigations for the 1%](https://www.tiraniddo.dev/2020/05/silent-exploit-mitigations-for-1.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/223-2024-10-effective-fuzzing-dav1d-case-study.pt-BR.md) · [Próximo post →](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md)
