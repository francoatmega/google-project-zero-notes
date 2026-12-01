# 229 · The Windows Registry Adventure #5: The regf file format

> **Windows Registry Adventure #5: formato regf**

🇺🇸 [Read in English](229-2024-12-the-windows-registry-adventure-5-regf.md)

| | |
|---|---|
| **Data** | 2024-12-19 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~90 min (20661 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `registry`, `regf`, `hive-format`, `windows-registry-adventure` |
| **CVEs** | [CVE-2022-35768](https://www.cve.org/CVERecord?id=CVE-2022-35768), [CVE-2022-37956](https://www.cve.org/CVERecord?id=CVE-2022-37956), [CVE-2022-37988](https://www.cve.org/CVERecord?id=CVE-2022-37988), [CVE-2022-38037](https://www.cve.org/CVERecord?id=CVE-2022-38037), [CVE-2023-21748](https://www.cve.org/CVERecord?id=CVE-2023-21748), [CVE-2023-38139](https://www.cve.org/CVERecord?id=CVE-2023-38139), [CVE-2024-26178](https://www.cve.org/CVERecord?id=CVE-2024-26178), [CVE-2024-43452](https://www.cve.org/CVERecord?id=CVE-2024-43452) |
| **Série** | [The Windows Registry Adventure](../../README.pt-BR.md#series-windows-registry-adventure) — parte 5 de 8 · ← [parte anterior](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md) · [próxima parte](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md) → |
| **Post original** | https://projectzero.google/2024/12/the-windows-registry-adventure-5-regf.html |

## Resumo

Descrição detalhada do formato regf (base block, bins, cells, keys, values, security descriptors), que representa a árvore tanto em disco quanto em memória.

## Checklist de estudo

- [ ] Base block e checksum
- [ ] Bins e cells
- [ ] Estruturas de keys/values

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟢 219 Windows Registry Adventure #2: história do recurso](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.pt-BR.md "Windows Registry Adventure #2: história do recurso")
- [🟢 222 Windows Registry Adventure #3: recursos de estudo](../../posts/2024/222-2024-06-the-windows-registry-adventure-3.pt-BR.md "Windows Registry Adventure #3: recursos de estudo")
- [🟡 224 Windows Registry Adventure #4: hives e layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.pt-BR.md "Windows Registry Adventure #4: hives e layout")

## Leia depois (posts posteriores que citam este)

- [🔴 233 Windows Registry Adventure #6: objetos de kernel](../../posts/2025/233-2025-04-the-windows-registry-adventure-6-kernel.pt-BR.md "Windows Registry Adventure #6: objetos de kernel")
- [🟡 235 Windows Registry Adventure #7: superfície de ataque](../../posts/2025/235-2025-05-the-windows-registry-adventure-7-attack-surface.pt-BR.md "Windows Registry Adventure #7: superfície de ataque")

<details><summary>Seções do post original</summary>

- The hive structure: header, bins and cells
- Base block
- Sequence1, Sequence2
- Major, Minor
- RootCell
- Length
- Flags
- LastReorganizeTime
- CheckSum
- Other fields
- Bins
- Cells
- Cell indexes
- Cell types
- Overview of cell types
- Deep dive into each cell type
- Key nodes
- Link nodes
- Subkey indexes
- Security descriptors
- Key values and value lists
- The hive loading and sanitization process
- Self-healing properties
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Windows Registry Deja Vu: The Return of Confused Deputies](https://j00ru.vexillium.org/talks/confidence-windows-registry-deja-vu-the-return-of-confused-deputies/)
- [Containerized registry hives in Windows](https://dfir.ru/2020/08/15/containerized-registry-hives-in-windows/)
- [What is the terminology for describing the various parts of the registry?](https://devblogs.microsoft.com/oldnewthing/20090204-00/?p=19263)
- [Syskey and sam](https://moyix.blogspot.com/2008/02/syskey-and-sam.html)
- [The uppercased hell](https://dfir.ru/2021/10/15/the-uppercased-hell/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/228-2024-12-qualcomm-dsp-driver-unexpectedly-excavating-exploit.pt-BR.md) · [Próximo post →](../../posts/2025/230-2025-01-windows-bug-class-accessing-trapped-com.pt-BR.md)
