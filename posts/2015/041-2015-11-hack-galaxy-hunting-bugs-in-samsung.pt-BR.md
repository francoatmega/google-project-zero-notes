# 041 · Hack The Galaxy: Hunting Bugs in the Samsung Galaxy S6 Edge

> **Hack The Galaxy - bugs no Samsung Galaxy S6 Edge**

🇺🇸 [Read in English](041-2015-11-hack-galaxy-hunting-bugs-in-samsung.md)

| | |
|---|---|
| **Data** | 2015-11-02 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~6 min (1315 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `samsung`, `galaxy-s6`, `oem`, `bug-bash` |
| **CVEs** | [CVE-2015-7888](https://www.cve.org/CVERecord?id=CVE-2015-7888), [CVE-2015-7889](https://www.cve.org/CVERecord?id=CVE-2015-7889), [CVE-2015-7890](https://www.cve.org/CVERecord?id=CVE-2015-7890), [CVE-2015-7891](https://www.cve.org/CVERecord?id=CVE-2015-7891), [CVE-2015-7892](https://www.cve.org/CVERecord?id=CVE-2015-7892), [CVE-2015-7893](https://www.cve.org/CVERecord?id=CVE-2015-7893), [CVE-2015-7895](https://www.cve.org/CVERecord?id=CVE-2015-7895), [CVE-2015-7898](https://www.cve.org/CVERecord?id=CVE-2015-7898) |
| **Post original** | https://projectzero.google/2015/11/hack-galaxy-hunting-bugs-in-samsung.html |

## Resumo

Resultado de uma semana de "bug bash" em um aparelho OEM: 11 bugs de alto impacto em drivers, parsers de imagem e apps da Samsung, mostrando que código OEM é uma superfície importante.

## Checklist de estudo

- [ ] Superfície de ataque de OEMs Android
- [ ] Drivers, codecs e apps privilegiados
- [ ] Metodologia de bug bash em equipe

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

## Referências externas citadas

**Blog post / write-up**

- [Remote code execution as system user on samsung phones](https://www.nowsecure.com/blog/2015/06/16/remote-code-execution-as-system-user-on-samsung-phones/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.pt-BR.md) · [Próximo post →](../../posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.pt-BR.md)
