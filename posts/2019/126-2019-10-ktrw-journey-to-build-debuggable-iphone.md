# KTRW: The journey to build a debuggable iPhone

> **KTRW: construindo um iPhone depurável**

| Campo | Valor |
|---|---|
| Nº | 126 |
| Data | 2019-10-28 |
| Autor | Brandon Azad |
| Tamanho | ~7040 palavras (~31 min de leitura) |
| Tags | `iOS`, `kernel debugging`, `KTRR`, `tooling` |
| Link | https://projectzero.google/2019/10/ktrw-journey-to-build-debuggable-iphone.html |

## Resumo

Brandon Azad cria um debugger de kernel para iPhones de produção usando registradores de debug do hardware e um bypass de KTRR, para pesquisadores sem dispositivos dev-fused.

## Tópicos para estudar

- [ ] KTRR e mitigações de hardware
- [ ] Registradores de debug do ARM / CoreSight
- [ ] iBoot
- [ ] Debugger de kernel GDB stub

<details><summary>Seções do post original</summary>

- The bootstrapping problem
- KTRR and other hardware mitigations
- The goals for a research iPhone
- iOS 10.1.1: The Yalu KTRR bypass
- iOS 11.1.2: Build your own iOS kernel debugger
- Researching iBoot
- All paths lead to debug registers
- Digging deeper
- Finding the registers
- Testing the debug registers
- More debugging features needed
- Bypassing KTRR
- KTRW
- Is this a security vulnerability?
- On research phones and SecureROM exploits
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [ARMv8 Architecture Reference Manual](https://static.docs.arm.com/ddi0487/ea/DDI0487E_a_armv8_arm.pdf?_ga=2.217107798.15093376.1567105706-274993115.1567105706)
- [Nailgun sp19](http://www.cs.wayne.edu/fengwei/paper/nailgun-sp19.pdf)
- [CoreSight Architecture Specification](https://static.docs.arm.com/ihi0029/e/coresight_v3_0_architecture_specification_IHI0029E.pdf)
- [DDI0480B coresight soc r1p0 trm](http://infocenter.arm.com/help/topic/com.arm.doc.ddi0480b/DDI0480B_coresight_soc_r1p0_trm.pdf)

**Blog post / Write-up**

- [How to debug coresight basics part 1](https://community.arm.com/developer/ip-products/processors/b/processors-ip-blog/posts/how-to-debug-coresight-basics-part-1)


## Posts do Project Zero citados neste post

- [116 — A very deep dive into iOS Exploit chains found in the wild](116-2019-08-a-very-deep-dive-into-ios-exploit.md)
- [117 — Implant Teardown](117-2019-08-implant-teardown.md)

---
[⬅ Voltar ao índice](../../README.md)
