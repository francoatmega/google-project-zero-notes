# 180 · Designing sockfuzzer, a network syscall fuzzer for XNU

> **Projetando sockfuzzer: fuzzer de syscalls de rede do XNU**

🇺🇸 [Read in English](180-2021-04-designing-sockfuzzer-network-syscall.md)

| | |
|---|---|
| **Data** | 2021-04-22 |
| **Autor** | Ned Williamson |
| **Tempo de leitura** | ~44 min (10030 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `sockfuzzer`, `xnu`, `libfuzzer`, `protobuf`, `userland-port` |
| **CVEs** | [CVE-2019-8605](https://www.cve.org/CVERecord?id=CVE-2019-8605) |
| **Post original** | https://projectzero.google/2021/04/designing-sockfuzzer-network-syscall.html |

## Resumo

Ned Williamson compila o código de rede do XNU em userspace para fuzzing com libFuzzer: boot, alocação, acesso à memória do usuário, threads, aleatoriedade e entrega de pacotes.

## Checklist de estudo

- [ ] Portar kernel para userland para fuzzing
- [ ] Stubbing de subsistemas
- [ ] Fuzzing estruturado (protobuf)

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — O fuzzer coverage-guided padrão; tem modos QEMU, Frida e Unicorn para alvos closed source. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) — Fuzzer do stack de rede do XNU rodando em userspace (arquivado).

## Leia antes

- [🟡 128 SockPuppet: exploit de kernel para iOS 12.4](../../posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.pt-BR.md "SockPuppet: exploit de kernel para iOS 12.4")

## Leia depois (posts posteriores que citam este)

- [🟡 254 Testando race conditions com tracing e injeção de atraso](../../posts/2026/254-2026-09-maccconc-race-condition.pt-BR.md "Testando race conditions com tracing e injeção de atraso")

<details><summary>Seções do post original</summary>

- Choosing Networking
- Booting Up
- Dynamic Memory Allocation
- Accessing User Memory
- Synchronization and Threads
- Randomness
- Authentication
- Packet Delivery

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [in the bind syscall (YouTube)](https://youtu.be/8cOx7vfszZU?t=366)

**Blog post / write-up**

- [The mbuf API is the stuff of nightmares](https://securitylab.github.com/research/apple-xnu-icmp-error-CVE-2018-4407)
- [Pulling jpegs out of thin air](https://lcamtuf.blogspot.com/2014/11/pulling-jpegs-out-of-thin-air.html)
- [Return of the ios sandbox escape lightspeeds back in the race](https://www.synacktiv.com/en/publications/return-of-the-ios-sandbox-escape-lightspeeds-back-in-the-race.html)
- [Apple reopens security flaw ios iphone](https://www.theguardian.com/technology/2019/aug/20/apple-reopens-security-flaw-ios-iphone)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/179-2021-04-policy-and-disclosure-2021-edition.pt-BR.md) · [Próximo post →](../../posts/2021/181-2021-05-fuzzing-ios-code-on-macos-at-native.pt-BR.md)
