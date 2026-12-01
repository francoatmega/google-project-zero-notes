# 037 · Stagefrightened?

> **Stagefrightened? - Explorando libstagefright**

🇺🇸 [Read in English](037-2015-09-stagefrightened.md)

| | |
|---|---|
| **Data** | 2015-09-16 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~19 min (4398 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Integer overflow / truncamento](../../TOPICS.pt-BR.md#bug_classes-integer-overflow), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass), [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop) |
| **Palavras-chave** | `stagefright`, `libstagefright`, `mp4`, `mediaserver`, `incomplete-patch` |
| **CVEs** | [CVE-2015-3864](https://www.cve.org/CVERecord?id=CVE-2015-3864) |
| **Post original** | https://projectzero.google/2015/09/stagefrightened.html |

## Resumo

Mark Brand demonstra exploit para CVE-2015-3864 (patch incompleto de bug do Stagefright) funcionando em Android 5+ (Nexus 5), discutindo a explorabilidade remota com ASLR.

## Checklist de estudo

- [ ] Parsing de MP4 no libstagefright
- [ ] Heap overflow em mediaserver
- [ ] ASLR no Android e brute force
- [ ] Patches incompletos

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 056 Return to libstagefright: explorando libutils no Android](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.pt-BR.md "Return to libstagefright: explorando libutils no Android")

## Referências externas citadas

**Blog post / write-up**

- [Exodus Intel](https://blog.exodusintel.com/2015/08/13/stagefright-mission-accomplished/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/036-2015-09-enabling-qr-codes-in-internet-explorer.pt-BR.md) · [Próximo post →](../../posts/2015/038-2015-09-kaspersky-mo-unpackers-mo-problems.pt-BR.md)
