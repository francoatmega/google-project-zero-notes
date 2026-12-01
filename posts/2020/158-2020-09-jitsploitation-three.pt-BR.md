# 158 · JITSploitation III: Subverting Control Flow

> **JITSploitation III: subvertendo control flow**

🇺🇸 [Read in English](158-2020-09-jitsploitation-three.md)

| | |
|---|---|
| **Data** | 2020-09-01 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~19 min (4458 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Bug de compilador JIT](../../TOPICS.pt-BR.md#bug_classes-jit-bug), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Bypass de PAC](../../TOPICS.pt-BR.md#techniques-pac-bypass), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `aprr`, `jit-hardening`, `shellcode-less`, `jitsploitation` |
| **CVEs** | [CVE-2020-9802](https://www.cve.org/CVERecord?id=CVE-2020-9802), [CVE-2020-9870](https://www.cve.org/CVERecord?id=CVE-2020-9870), [CVE-2020-9910](https://www.cve.org/CVERecord?id=CVE-2020-9910) |
| **Série** | [JITSploitation](../../README.pt-BR.md#series-jitsploitation) — parte 3 de 3 · ← [parte anterior](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md) |
| **Post original** | https://projectzero.google/2020/09/jitsploitation-three.html |

## Resumo

Contornar hardenings de JIT do iOS (APRR, PAC): exploração sem shellcode, races, ponteiros de código não protegidos, Mach messages e signal handlers.

## Checklist de estudo

- [ ] APRR e JIT write-protect
- [ ] PAC em userspace
- [ ] Técnicas sem shellcode

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. <sub>CTF / wargame · avançado</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>

## Leia antes

- [🔴 159 JITSploitation II: obtendo R/W](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md "JITSploitation II: obtendo R/W")
- [🔴 105 Examinando Pointer Authentication no iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md "Examinando Pointer Authentication no iPhone XS")
- [🔴 133 iPhone remoto parte 3: da memory corruption ao JavaScript](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md "iPhone remoto parte 3: da memory corruption ao JavaScript")
- [🔴 157 JITSploitation I: um bug de JIT](../../posts/2020/157-2020-09-jitsploitation-one.pt-BR.md "JITSploitation I: um bug de JIT")

## Leia depois (posts posteriores que citam este)

- [🔴 159 JITSploitation II: obtendo R/W](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md "JITSploitation II: obtendo R/W")

<details><summary>Seções do post original</summary>

- The Evolution of iOS JIT Hardenings
- APRR
- PAC
- Summary
- Bypassing The JIT Hardenings
- Shellcode-less Exploitation
- Race Conditions
- Unprotected Code Pointers
- Manipulating Mach Messages
- Abusing Signal Handlers
- Variants
- Summary
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)
- [Evolution of iOS mitigations](https://papers.put.as/papers/ios/2019/Siguza_-_Mitigations.pdf)

**Talk / slides / vídeo**

- [Bulletproof JIT](https://www.blackhat.com/docs/us-16/materials/us-16-Krstic.pdf)
- [demonstrated in the past (YouTube)](https://youtu.be/a0yPYpmUpIA)

**Blog post / write-up**

- [Introducing the b3 jit compiler](https://webkit.org/blog/5852/introducing-the-b3-jit-compiler/)
- [Mach msg header](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/mach_msg_header.html)
- [Catch exception raise](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/catch_exception_raise.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/157-2020-09-jitsploitation-one.pt-BR.md) · [Próximo post →](../../posts/2020/159-2020-09-jitsploitation-two.pt-BR.md)
