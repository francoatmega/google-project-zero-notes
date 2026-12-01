# 128 · SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4

> **SockPuppet: exploit de kernel para iOS 12.4**

🇺🇸 [Read in English](128-2019-12-sockpuppet-walkthrough-of-kernel.md)

| | |
|---|---|
| **Data** | 2019-12-10 |
| **Autor** | Ned Williamson |
| **Tempo de leitura** | ~38 min (8680 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `xnu`, `sockets`, `protobuf`, `tfp0`, `sockpuppet` |
| **CVEs** | [CVE-2019-8605](https://www.cve.org/CVERecord?id=CVE-2019-8605) |
| **Post original** | https://projectzero.google/2019/12/sockpuppet-walkthrough-of-kernel.html |

## Resumo

Ned Williamson mostra como fuzzing de rede (protobuf) achou um UAF em sockets XNU (CVE-2019-8605) e o processo, como iniciante em iOS, de transformá-lo em tfp0.

## Checklist de estudo

- [ ] Fuzzing de stack de rede com protobuf
- [ ] UAF e heap spray no XNU
- [ ] tfp0 e estruturas falsas

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) — Fuzzer do stack de rede do XNU rodando em userspace (arquivado).

## Leia antes

- [🟡 024 O que é uma "boa" vulnerabilidade de memory corruption? (parte 1/4)](../../posts/2015/024-2015-06-what-is-good-memory-corruption.pt-BR.md "O que é uma 'boa' vulnerabilidade de memory corruption? (parte 1/4)")
- [🔴 105 Examinando Pointer Authentication no iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md "Examinando Pointer Authentication no iPhone XS")
- [🔴 118 Cadeia de exploits iOS ITW 1](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.pt-BR.md "Cadeia de exploits iOS ITW 1")
- [🔴 119 Cadeia de exploits iOS ITW 2](../../posts/2019/119-2019-08-in-wild-ios-exploit-chain-2.pt-BR.md "Cadeia de exploits iOS ITW 2")

## Leia depois (posts posteriores que citam este)

- [🔴 133 iPhone remoto parte 3: da memory corruption ao JavaScript](../../posts/2020/133-2020-01-remote-iphone-exploitation-part-3.pt-BR.md "iPhone remoto parte 3: da memory corruption ao JavaScript")
- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")
- [🟡 180 Projetando sockfuzzer: fuzzer de syscalls de rede do XNU](../../posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.pt-BR.md "Projetando sockfuzzer: fuzzer de syscalls de rede do XNU")

<details><summary>Seções do post original</summary>

- Introduction
- Bug Hunting
- Why network fuzzing?
- From Protobuf to PoC
- Exploitation
- How use after free works
- Bootstrapping better primitives
- Implementing and testing the heap spray
- Learning about tfp0
- Defeating ASLR and faking data structures
- Injecting our kernel_task port
- Evaluating PAC and MTE
- The iOS Exploit Meta
- A bug’s life
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [here (YouTube)](https://www.youtube.com/watch?v=YV3jewkUJ54)
- [Cansecwest 2017 portal to the ios core](https://www.slideshare.net/i0n1c/cansecwest-2017-portal-to-the-ios-core)

**Blog post / write-up**

- [ICMP packet parsing buffer overflow](https://lgtm.com/blog/apple_xnu_icmp_error_CVE-2018-4407)
- [Adopting arm memory tagging extension](https://security.googleblog.com/2019/08/adopting-arm-memory-tagging-extension.html)
- [Enhancing memory safety](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/enhancing-memory-safety)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.pt-BR.md) · [Próximo post →](../../posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.pt-BR.md)
