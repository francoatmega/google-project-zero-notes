# 235 · The Windows Registry Adventure #7: Attack surface analysis

> **Windows Registry Adventure #7: superfície de ataque**

🇺🇸 [Read in English](235-2025-05-the-windows-registry-adventure-7-attack-surface.md)

| | |
|---|---|
| **Data** | 2025-05-23 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~104 min (24035 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `registry`, `refcounting`, `self-healing`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-34707](https://www.cve.org/CVERecord?id=CVE-2022-34707), [CVE-2023-21772](https://www.cve.org/CVERecord?id=CVE-2023-21772), [CVE-2023-28248](https://www.cve.org/CVERecord?id=CVE-2023-28248), [CVE-2023-35356](https://www.cve.org/CVERecord?id=CVE-2023-35356), [CVE-2023-35382](https://www.cve.org/CVERecord?id=CVE-2023-35382), [CVE-2023-38139](https://www.cve.org/CVERecord?id=CVE-2023-38139), [CVE-2023-38154](https://www.cve.org/CVERecord?id=CVE-2023-38154), [CVE-2024-43641](https://www.cve.org/CVERecord?id=CVE-2024-43641) |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 7 de 8 · ← [parte anterior](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md) · [próxima parte](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.pt-BR.md) → |
| **Post original** | https://projectzero.google/2025/05/the-windows-registry-adventure-7-attack-surface.html |

## Resumo

Propriedades de segurança e superfície do Registro: refcount manual, self-healing, OOM, sucesso parcial, complexidade e pontos de entrada.

## Checklist de estudo

- [ ] Classes de bugs recorrentes
- [ ] Pontos de entrada (hive loading, syscalls)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 084 Detectando memory disclosure no kernel - whitepaper](../../posts/2018/084-2018-06-detecting-kernel-memory-disclosure.pt-BR.md "Detectando memory disclosure no kernel - whitepaper")
- [🔴 178 Who Contains the Containers? (Windows containers)](../../posts/2021/178-2021-04-who-contains-containers.pt-BR.md "Who Contains the Containers? (Windows containers)")
- [🟢 219 Windows Registry Adventure #2: história do recurso](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md "Windows Registry Adventure #2: história do recurso")
- [🟡 224 Windows Registry Adventure #4: hives e layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md "Windows Registry Adventure #4: hives e layout")
- [🟡 229 Windows Registry Adventure #5: formato regf](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md "Windows Registry Adventure #5: formato regf")
- [🔴 233 Windows Registry Adventure #6: objetos de kernel](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md "Windows Registry Adventure #6: objetos de kernel")

## Leia depois (posts posteriores que citam este)

- [🔴 236 Windows Registry Adventure #8: exploração de memory corruption em hives](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.pt-BR.md "Windows Registry Adventure #8: exploração de memory corruption em hives")

<details><summary>Seções do post original</summary>

- Security properties
- Broad range of bug classes
- Manual reference counting
- Aggressive self-healing and recovery
- Unclear boundaries between hard and conventional format requirements
- Susceptibility to mishandling OOM conditions
- Susceptibility to mishandling partial successes
- Overall complexity introduced over time
- Entry points
- Hive loading
- App hives
- User hives and Mandatory User Profiles
- Log file parsing: .LOG/.LOG1/.LOG2
- Log file parsing: KTM logs
- Direct registry operations through standard syscalls
- Incorporating advanced features
- Predefined keys and symbolic links
- Registry virtualization
- Transactions
- Layered keys
- Alternative registry attack targets
- Drivers implementing registry callbacks
- Privileged registry clients: programs and drivers
- Vulnerability primitives
- Pool memory corruption

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Practical Exploitation of Registry Vulnerabilities in the Windows Kernel](https://j00ru.vexillium.org/talks/offensivecon-practical-exploitation-of-windows-registry-vulnerabilities/)
- [Case study of recent Windows vulnerabilities](https://j00ru.vexillium.org/slides/2010/confidence.pdf)

**Blog post / write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Diagnosing why you cannot create a stable subkey under a volatile parent key](https://devblogs.microsoft.com/oldnewthing/20170525-00/?p=96225)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.pt-BR.md) · [Próximo post →](../../posts/2025/236-2025-05-the-windows-registry-adventure-8-exploitation.pt-BR.md)
