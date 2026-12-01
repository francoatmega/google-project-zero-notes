# 110 · Virtually Unlimited Memory: Escaping the Chrome Sandbox

> **Virtually Unlimited Memory: escapando do sandbox do Chrome**

🇺🇸 [Read in English](110-2019-04-virtually-unlimited-memory-escaping.md)

| | |
|---|---|
| **Data** | 2019-04-11 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~16 min (3768 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Navegador](../../TOPICS.pt-BR.md#components-browser), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain), [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass) |
| **Palavras-chave** | `chrome`, `mojo`, `browser-process`, `full-chain` |
| **CVEs** | [CVE-2019-5782](https://www.cve.org/CVERecord?id=CVE-2019-5782) |
| **Post original** | https://projectzero.google/2019/04/virtually-unlimited-memory-escaping.html |

## Resumo

Mark Brand constrói full chain do Chrome: bug de renderer + UAF no browser process via Mojo, com passos de trigger, substituição, info leaks e bypass de ASLR.

## Checklist de estudo

- [ ] Mojo IPC e interfaces privilegiadas
- [ ] UAF no browser process
- [ ] Info leaks em sequência
- [ ] Full chain renderer → browser

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 169 Série ITW: Chrome "Infinity Bug"](../../posts/2021/169-2021-01-in-wild-series-chrome-infinity-bug.pt-BR.md "Série ITW: Chrome 'Infinity Bug'")

<details><summary>Seções do post original</summary>

- Introduction
- Getting started
- Exploiting the renderer
- Talking to the Browser Process
- The bug
- Step 1: A Trigger
- Step 2: Replacement
- Step 3: Information Leak
- Step 4: Information Leak (round #2)
- Step 5: ASLR Bypass
- Roadmap
- Conclusions

</details>

## Referências externas citadas

**Blog post / write-up**

- [Important abstractions and data structures](https://www.chromium.org/developers/coding-style/important-abstractions-and-data-structures)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.pt-BR.md) · [Próximo post →](../../posts/2019/111-2019-04-windows-exploitation-tricks-abusing.pt-BR.md)
