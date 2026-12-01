# 219 · The Windows Registry Adventure #2: A brief history of the feature

> **Windows Registry Adventure #2: história do recurso**

🇺🇸 [Read in English](219-2024-04-the-windows-registry-adventure-2.md)

| | |
|---|---|
| **Data** | 2024-04-18 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~10 min (2405 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Palavras-chave** | `registry`, `history`, `windows-registry-adventure` |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 2 de 8 · ← [parte anterior](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.pt-BR.md) · [próxima parte](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/04/the-windows-registry-adventure-2.html |

## Resumo

Evolução do Registro do Windows 3.1 ao moderno, essencial para entender decisões de design.

## Checklist de estudo

- [ ] Windows 3.1/NT/95
- [ ] Evolução e compatibilidade

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>

## Leia antes

- [🟡 218 Windows Registry Adventure #1: introdução e resultados](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.pt-BR.md "Windows Registry Adventure #1: introdução e resultados")

## Leia depois (posts posteriores que citam este)

- [🟢 222 Windows Registry Adventure #3: recursos de estudo](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md "Windows Registry Adventure #3: recursos de estudo")
- [🟡 224 Windows Registry Adventure #4: hives e layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md "Windows Registry Adventure #4: hives e layout")
- [🟡 229 Windows Registry Adventure #5: formato regf](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.pt-BR.md "Windows Registry Adventure #5: formato regf")
- [🔴 233 Windows Registry Adventure #6: objetos de kernel](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md "Windows Registry Adventure #6: objetos de kernel")
- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")

<details><summary>Seções do post original</summary>

- Windows 3.1
- Windows NT 3.1, 3.5 and 3.51
- Windows 95
- Windows NT 4.0
- Modern times

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/218-2024-04-the-windows-registry-adventure-1.pt-BR.md) · [Próximo post →](../../posts/2024/220-2024-06-driving-forward-in-android-drivers.pt-BR.md)
