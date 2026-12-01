# 053 · How to Compromise the Enterprise Endpoint

> **Como comprometer o endpoint corporativo (Symantec)**

🇺🇸 [Read in English](053-2016-06-how-to-compromise-enterprise-endpoint.md)

| | |
|---|---|
| **Data** | 2016-06-28 |
| **Autor** | Tavis Ormandy |
| **Tempo de leitura** | ~7 min (1622 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Antivírus e produtos de segurança](../../TOPICS.pt-BR.md#components-antivirus), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Stack overflow](../../TOPICS.pt-BR.md#bug_classes-stack-overflow), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `symantec`, `norton`, `unpackers`, `wormable`, `powerpoint` |
| **CVEs** | [CVE-2016-2208](https://www.cve.org/CVERecord?id=CVE-2016-2208) |
| **Post original** | https://projectzero.google/2016/06/how-to-compromise-enterprise-endpoint.html |

## Resumo

Tavis publica várias RCEs "wormable" no motor da Symantec/Norton, incluindo unpacker rodando no kernel e stack overflow em parsing de PowerPoint, exploráveis só enviando um arquivo.

## Checklist de estudo

- [ ] Unpackers rodando com privilégio de kernel
- [ ] Stack buffer overflow em parsers de formatos
- [ ] Heurísticas (BloodHound) como superfície
- [ ] Vetores sem interação (email, download)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) — Tutoriais clássicos de exploit development no Windows: SEH, egghunters, heap spray e exploração do HEVD. <sub>leitura · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟡 023 Análise e exploração de vulnerabilidade no ESET](../../posts/2015/023-2015-06-analysis-and-exploitation-of-eset.pt-BR.md "Análise e exploração de vulnerabilidade no ESET")
- [🟢 038 Kaspersky: Mo Unpackers, Mo Problems](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.pt-BR.md "Kaspersky: Mo Unpackers, Mo Problems")
- [🟡 044 FireEye: Vulnerability of the Beast](../../posts/2015/044-2015-12-fireeye-exploitation-project-zeros.pt-BR.md "FireEye: Vulnerability of the Beast")

<details><summary>Seções do post original</summary>

- Posted by Tavis Ormandy.
- CVE-2016-2208: Vulnerability Details
- PowerPoint Stream Stack Buffer Overflow
- BloodHound Heuristics
- Exploitation
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Here](https://www.symantec.com/avcenter/reference/heuristc.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.pt-BR.md) · [Próximo post →](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md)
