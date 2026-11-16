# JITSploitation III: Subverting Control Flow

> **JITSploitation III: subvertendo control flow**

| Campo | Valor |
|---|---|
| Nº | 158 |
| Data | 2020-09-01 |
| Autor | Samuel Groß |
| Tamanho | ~4458 palavras (~19 min de leitura) |
| Tags | `iOS`, `JIT hardening`, `APRR`, `PAC` |
| Link | https://projectzero.google/2020/09/jitsploitation-three.html |

## Resumo

Contornar hardenings de JIT do iOS (APRR, PAC): exploração sem shellcode, races, ponteiros de código não protegidos, Mach messages e signal handlers.

## Tópicos para estudar

- [ ] APRR e JIT write-protect
- [ ] PAC em userspace
- [ ] Técnicas sem shellcode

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Attacking javascript engines](http://www.phrack.org/papers/attacking_javascript_engines.html)
- [Evolution of iOS mitigations](https://papers.put.as/papers/ios/2019/Siguza_-_Mitigations.pdf)

**Talk / Slides / Vídeo**

- [Bulletproof JIT](https://www.blackhat.com/docs/us-16/materials/us-16-Krstic.pdf)
- [demonstrated in the past (YouTube)](https://youtu.be/a0yPYpmUpIA)

**Blog post / Write-up**

- [Introducing the b3 jit compiler](https://webkit.org/blog/5852/introducing-the-b3-jit-compiler/)
- [Mach msg header](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/mach_msg_header.html)
- [Catch exception raise](http://web.mit.edu/darwin/src/modules/xnu/osfmk/man/catch_exception_raise.html)


## Posts do Project Zero citados neste post

- [105 — Examining Pointer Authentication on the iPhone XS](../2019/105-2019-02-examining-pointer-authentication-on.md)
- [133 — Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](133-2020-01-remote-iphone-exploitation-part-3.md)
- [157 — JITSploitation I: A JIT Bug](157-2020-09-jitsploitation-one.md)
- [159 — JITSploitation II: Getting Read/Write](159-2020-09-jitsploitation-two.md)

---
[⬅ Voltar ao índice](../../README.md)
