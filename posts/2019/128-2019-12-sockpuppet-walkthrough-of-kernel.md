# SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4

> **SockPuppet: exploit de kernel para iOS 12.4**

| Campo | Valor |
|---|---|
| Nº | 128 |
| Data | 2019-12-10 |
| Autor | Ned Williamson |
| Tamanho | ~8680 palavras (~38 min de leitura) |
| Tags | `iOS`, `kernel`, `UAF`, `fuzzing de rede` |
| Link | https://projectzero.google/2019/12/sockpuppet-walkthrough-of-kernel.html |

## Resumo

Ned Williamson mostra como fuzzing de rede (protobuf) achou um UAF em sockets XNU (CVE-2019-8605) e o processo, como iniciante em iOS, de transformá-lo em tfp0.

## Tópicos para estudar

- [ ] Fuzzing de stack de rede com protobuf
- [ ] UAF e heap spray no XNU
- [ ] tfp0 e estruturas falsas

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [here (YouTube)](https://www.youtube.com/watch?v=YV3jewkUJ54)
- [Cansecwest 2017 portal to the ios core](https://www.slideshare.net/i0n1c/cansecwest-2017-portal-to-the-ios-core)

**Blog post / Write-up**

- [ICMP packet parsing buffer overflow](https://lgtm.com/blog/apple_xnu_icmp_error_CVE-2018-4407)
- [Adopting arm memory tagging extension](https://security.googleblog.com/2019/08/adopting-arm-memory-tagging-extension.html)
- [Enhancing memory safety](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/enhancing-memory-safety)


## Posts do Project Zero citados neste post

- [024 — What is a "good" memory corruption vulnerability?](../2015/024-2015-06-what-is-good-memory-corruption.md)
- [105 — Examining Pointer Authentication on the iPhone XS](105-2019-02-examining-pointer-authentication-on.md)
- [118 — In-the-wild iOS Exploit Chain 1](118-2019-08-in-wild-ios-exploit-chain-1.md)
- [119 — In-the-wild iOS Exploit Chain 2](119-2019-08-in-wild-ios-exploit-chain-2.md)

---
[⬅ Voltar ao índice](../../README.md)
