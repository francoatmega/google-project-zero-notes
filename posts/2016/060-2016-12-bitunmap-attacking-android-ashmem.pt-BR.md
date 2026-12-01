# 060 · BitUnmap: Attacking Android Ashmem

> **BitUnmap: atacando o ashmem do Android**

🇺🇸 [Read in English](060-2016-12-bitunmap-attacking-android-ashmem.md)

| | |
|---|---|
| **Data** | 2016-12-01 |
| **Autor** | Gal Beniamini |
| **Tempo de leitura** | ~20 min (4657 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [ROP / JOP](../../TOPICS.pt-BR.md#techniques-rop), [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass) |
| **Palavras-chave** | `ashmem`, `shared-memory`, `system-server`, `binder` |
| **CVEs** | [CVE-2016-6707](https://www.cve.org/CVERecord?id=CVE-2016-6707) |
| **Post original** | https://projectzero.google/2016/12/bitunmap-attacking-android-ashmem.html |

## Resumo

Gal Beniamini mostra como suposições falsas sobre o ashmem levam a bug em código de sistema (system_server), com estratégia de exploração incluindo ROP curto e moldagem do address space para evitar bypass de ASLR.

## Checklist de estudo

- [ ] Ashmem e memória compartilhada no Android
- [ ] Abstrações vazadas como fonte de bugs
- [ ] Escolha de serviço e estrutura alvo
- [ ] ROP e moldagem de address space

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 062 Lifting the (Hyper) Visor: bypass do RKP da Samsung](../../posts/2017/062-2017-02-lifting-hyper-visor-bypassing-samsungs.pt-BR.md "Lifting the (Hyper) Visor: bypass do RKP da Samsung")
- [🔴 068 Over The Air: Broadcom Wi-Fi (Parte 2) - do chip ao kernel](../../posts/2017/068-2017-04-over-air-exploiting-broadcoms-wi-fi.pt-BR.md "Over The Air: Broadcom Wi-Fi (Parte 2) - do chip ao kernel")
- [🔴 072 Trust Issues: explorando TEEs TrustZone](../../posts/2017/072-2017-07-trust-issues-exploiting-trustzone-tees.pt-BR.md "Trust Issues: explorando TEEs TrustZone")

<details><summary>Seções do post original</summary>

- One Device to Bind Them
- Sharing (memory) is Caring
- Mismatching Assumptions
- Thinking of an Exploit Strategy
- Finding a Target Service
- Finding a Target Data Structure
- Hanging by a Thread
- A Short ROP Chain
- Bypassing the need to Bypass ASLR
- Shaping the Address Space
- Putting it All Together
- Afterword
- Timeline

</details>

## Referências externas citadas

**Paper / PDF**

- [Binder](https://www.nds.rub.de/media/attachments/files/2012/03/binder.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/059-2016-11-breaking-chain.pt-BR.md) · [Próximo post →](../../posts/2016/061-2016-12-chrome-os-exploit-one-byte-overflow-and.pt-BR.md)
