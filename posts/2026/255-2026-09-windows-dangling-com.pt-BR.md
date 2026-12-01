# 255 · Windows Exploitation Techniques: Dangling COM Object Registrations

> **Windows Exploitation Techniques: registros COM pendentes**

🇺🇸 [Read in English](255-2026-09-windows-dangling-com.md)

| | |
|---|---|
| **Data** | 2026-09-21 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~7 min (1654 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Abuso de COM](../../TOPICS.pt-BR.md#techniques-com-abuse), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `dangling-com-registration`, `crossdevice`, `custom-marshaling`, `incomplete-fix` |
| **CVEs** | [CVE-2026-50343](https://www.cve.org/CVERecord?id=CVE-2026-50343), [CVE-2026-66804](https://www.cve.org/CVERecord?id=CVE-2026-66804) |
| **Série** | [Windows Exploitation Tricks / Techniques](../../README.pt-BR.md#series-windows-exploitation-tricks) — parte 10 de 10 · ← [parte anterior](../../posts/2025/244-2025-12-windows-exploitation-techniques.pt-BR.md) |
| **Post original** | https://projectzero.google/2026/09/windows-dangling-com.html |

## Resumo

Abuso de registro COM pendente (CrossDevice, "Dark Elevator") e fix incompleto (CVE-2026-66804) com marshaling customizado.

## Checklist de estudo

- [ ] Registro COM e servidores
- [ ] Custom marshaling
- [ ] Fixes incompletos

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [OleView.NET](https://github.com/tyranid/oleviewdotnet) — Ferramenta do Forshaw para enumerar e chamar classes, interfaces e proxies COM — ponto de partida para pesquisa em COM. <sub>ferramenta · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>

## Leia antes

- [🟡 244 Windows Exploitation Techniques: vencendo races com path lookups](../../posts/2025/244-2025-12-windows-exploitation-techniques.pt-BR.md "Windows Exploitation Techniques: vencendo races com path lookups")

<details><summary>Seções do post original</summary>

- Abuse Custom COM Marshaling, Again
- Finding the Original Dangling COM Object Registration

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2026/254-2026-09-maccconc-race-condition.pt-BR.md) · [Próximo post →](../../posts/2026/256-2026-10-emergency-patching.pt-BR.md)
