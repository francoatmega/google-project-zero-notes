# Designing sockfuzzer, a network syscall fuzzer for XNU

> **Projetando sockfuzzer: fuzzer de syscalls de rede do XNU**

| Campo | Valor |
|---|---|
| Nº | 180 |
| Data | 2021-04-22 |
| Autor | Ned Williamson |
| Tamanho | ~10241 palavras (~45 min de leitura) |
| Tags | `XNU`, `fuzzing`, `libFuzzer` |
| Link | https://projectzero.google/2021/04/designing-sockfuzzer-network-syscall.html |

## Resumo

Ned Williamson compila o código de rede do XNU em userspace para fuzzing com libFuzzer: boot, alocação, acesso à memória do usuário, threads, aleatoriedade e entrega de pacotes.

## Tópicos para estudar

- [ ] Portar kernel para userland para fuzzing
- [ ] Stubbing de subsistemas
- [ ] Fuzzing estruturado (protobuf)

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [in the bind syscall (YouTube)](https://youtu.be/8cOx7vfszZU?t=366)

**Blog post / Write-up**

- [The mbuf API is the stuff of nightmares](https://securitylab.github.com/research/apple-xnu-icmp-error-CVE-2018-4407)
- [Pulling jpegs out of thin air](https://lcamtuf.blogspot.com/2014/11/pulling-jpegs-out-of-thin-air.html)
- [Return of the ios sandbox escape lightspeeds back in the race](https://www.synacktiv.com/en/publications/return-of-the-ios-sandbox-escape-lightspeeds-back-in-the-race.html)
- [Apple reopens security flaw ios iphone](https://www.theguardian.com/technology/2019/aug/20/apple-reopens-security-flaw-ios-iphone)


## Posts do Project Zero citados neste post

- [128 — SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4](../2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md)

---
[⬅ Voltar ao índice](../../README.md)
