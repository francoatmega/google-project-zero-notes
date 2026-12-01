# 227 · Windows Tooling Updates: OleView.NET

> **Atualizações do OleView.NET**

🇺🇸 [Read in English](227-2024-12-windows-tooling-updates-oleviewnet.md)

| | |
|---|---|
| **Data** | 2024-12-12 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~13 min (3010 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `oleview-net`, `com`, `proxies` |
| **Post original** | https://projectzero.google/2024/12/windows-tooling-updates-oleviewnet.html |

## Resumo

Melhorias no OleView.NET para pesquisar serviços COM: formatar interfaces, gerar a partir de proxies e chamar métodos.

## Checklist de estudo

- [ ] Pesquisa de superfície COM
- [ ] Proxies e definições de interface

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟡 129 Chamando servidores RPC locais do Windows via .NET](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md "Chamando servidores RPC locais do Windows via .NET")

<details><summary>Seções do post original</summary>

- Using the OleView.NET Tooling
- Researching COM Services
- Formatting Interfaces Definitions
- Genering Interfaces from a Proxy Definition
- Calling Interface Methods

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [DCOM Research for Everyone!](https://github.com/tyranid/infosec-presentations/blob/master/Bluehat/2024/DCOM%2520Research%2520for%2520Everyone!.pdf)

**Blog post / write-up**

- [Sandbox attacksurface analysis tools.v1](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools.v1)
- [Similar project](https://blog.exatrack.com/STUBborn/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.pt-BR.md) · [Próximo post →](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.pt-BR.md)
