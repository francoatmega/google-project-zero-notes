# 109 · Splitting atoms in XNU

> **Splitting atoms in XNU**

🇺🇸 [Read in English](109-2019-04-splitting-atoms-in-xnu.md)

| | |
|---|---|
| **Data** | 2019-04-01 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~31 min (7084 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [IPC (COM, Mach, Binder, Mojo...)](../../TOPICS.pt-BR.md#components-ipc), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition), [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Escape de sandbox](../../TOPICS.pt-BR.md#techniques-sandbox-escape), [Bypass de PAC](../../TOPICS.pt-BR.md#techniques-pac-bypass) |
| **Palavras-chave** | `xnu`, `vm-map-copy`, `double-fetch`, `xpc`, `toctou` |
| **CVEs** | [CVE-2017-2456](https://www.cve.org/CVERecord?id=CVE-2017-2456), [CVE-2019-6213](https://www.cve.org/CVERecord?id=CVE-2019-6213) |
| **Post original** | https://projectzero.google/2019/04/splitting-atoms-in-xnu.html |

## Resumo

Bug de locking no subsistema de memória virtual do XNU cria memória compartilhada inesperada, gerando um TOCTOU que vira heap overflow no XPC, usado para escapar do sandbox; inclui discussão de PAC.

## Checklist de estudo

- [ ] Memória virtual do XNU e vm_map_copy
- [ ] Double fetch / TOCTOU
- [ ] XPC parsing
- [ ] PAC primitives em userspace

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Kernel open source da Apple: leia o código de Mach, IOKit e VM discutido nos posts. <sub>leitura · avançado</sub>

## Leia antes

- [🔴 105 Examinando Pointer Authentication no iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md "Examinando Pointer Authentication no iPhone XS")

## Leia depois (posts posteriores que citam este)

- [🔴 118 Cadeia de exploits iOS ITW 1](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.pt-BR.md "Cadeia de exploits iOS ITW 1")
- [🔴 150 One Byte to rule them all (iOS)](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.pt-BR.md "One Byte to rule them all (iOS)")

<details><summary>Seções do post original</summary>

- TL;DR
- Part I: A virtual memory bug
- What's in your space?
- Copyin'
- Only mostly atomic...
- Overlap
- build-your-own-bug with virtual memory issues
- Part II: Escaping userspace sandboxes with PAC
- unPACking Pointer Authentication Codes
- PAC primitives
- Necessary compromises...
- Exploiting memory corruption in the presence of PAC
- goto 10
- Gadget Collection
- Stealing sock(et)s
- remote space introspection
- Conclusions

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [BeVX 2018 Crashing to root](https://bazad.github.io/presentations/beVX-2018-Crashing-to-root.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.pt-BR.md) · [Próximo post →](../../posts/2019/110-2019-04-virtually-unlimited-memory-escaping.pt-BR.md)
