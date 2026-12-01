# 020 · In-Console-Able

> **In-Console-Able - escapando de job objects no Windows**

🇺🇸 [Read in English](020-2015-05-in-console-able.md)

| | |
|---|---|
| **Data** | 2015-05-04 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~12 min (2689 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Sandbox](../../TOPICS.pt-BR.md#components-sandbox), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape) |
| **Palavras-chave** | `job-objects`, `console-driver`, `conhost`, `chrome` |
| **Post original** | https://projectzero.google/2015/05/in-console-able.html |

## Resumo

Bug não corrigido no Windows 8.1 no driver de console que permite escapar de job objects restritivos, útil para cadeias de sandbox escape no Chrome; inclui como testar o exploit dentro de um renderer.

## Checklist de estudo

- [ ] Job objects e restrições de criação de processos
- [ ] Driver de console (conhost) e sua superfície
- [ ] Testar código dentro do renderer do Chrome
- [ ] Fragilidade de sandboxes user-mode no Windows

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) — Módulo PowerShell e ferramentas para inspecionar tokens, objetos, servidores RPC/COM e o que um processo em sandbox alcança. <sub>ferramenta · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 140 Uma mudança de uma linha que quebrou o sandbox do Chrome](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.pt-BR.md "Uma mudança de uma linha que quebrou o sandbox do Chrome")

<details><summary>Seções do post original</summary>

- Windows Job Objects
- Console Driver Vulnerability
- Exploiting the Issue in a Chrome Renderer
- Custom Test Code in a Renderer
- Testing the Exploit
- Capturing New Process
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Windows Sandbox Paradox (SC2015).mp4](https://ia601501.us.archive.org/15/items/shmoocon-2015-videos-playlist/Windows%20Sandbox%20Paradox%20%5BSC2015%5D.mp4)
- [The windows sandbox paradox](http://nullcon.net/website/archives/ppt/goa-15/the-windows-sandbox-paradox.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/019-2015-04-a-tale-of-two-exploits.pt-BR.md) · [Próximo post →](../../posts/2015/021-2015-06-dude-wheres-my-heap.pt-BR.md)
