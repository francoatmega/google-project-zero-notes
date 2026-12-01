# 165 · An iOS hacker tries Android

> **Um hacker de iOS tenta Android**

🇺🇸 [Read in English](165-2020-12-an-ios-hacker-tries-android.md)

| | |
|---|---|
| **Data** | 2020-12-21 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~57 min (13117 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow), [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Heap grooming / feng shui](../../TOPICS.pt-BR.md#techniques-heap-grooming), [Bypass de KASLR](../../TOPICS.pt-BR.md#techniques-kaslr-bypass), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `samsung`, `npu`, `pan`, `cfi`, `ios-vs-android` |
| **CVEs** | [CVE-2017-2370](https://www.cve.org/CVERecord?id=CVE-2017-2370), [CVE-2020-28343](https://www.cve.org/CVERecord?id=CVE-2020-28343), [CVE-2020-3837](https://www.cve.org/CVERecord?id=CVE-2020-3837) |
| **Post original** | https://projectzero.google/2020/12/an-ios-hacker-tries-android.html |

## Resumo

Brandon Azad explora bugs no driver NPU da Samsung (heap overflow e out-of-bounds addition) comparando técnicas de exploração Android vs. iOS: heap shaping, manipulação de stack e bypass de mitigações.

## Checklist de estudo

- [ ] Driver NPU Samsung
- [ ] Diferenças de exploração iOS x Android
- [ ] Heap shaping no kernel Linux/Android
- [ ] Bypass de KASLR, PAN, CFI

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 069 Exploração orientada a exceções no iOS](../../posts/2017/069-2017-04-exception-oriented-exploitation-on-ios.pt-BR.md "Exploração orientada a exceções no iOS")
- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")

<details><summary>Seções do post original</summary>

- The initial vulnerability report
- 🤖 📱 🧠 👓 🐛🐛
- The heap overflow
- The out-of-bounds addition
- "Hey Siri, how do I exploit Android?"
- Thought experiment: an iOS heap overflow
- Thought experiment: an iOS out-of-bounds addition
- Choosing a path
- Heap shaping
- Stack manipulation
- The write path
- Blocking problems
- Revisiting the read
- Revisiting the write
- Total meltdown
- Revisiting the write (again)
- Sizing the overflow
- Controlling the contents
- The ultimate ROP
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [IPC Voucher UaF Remote Jailbreak Stage 2 (EN)](http://blogs.360.cn/post/IPC%20Voucher%20UaF%20Remote%20Jailbreak%20Stage%202%20(EN).html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md) · [Próximo post →](../../posts/2021/166-2021-01-in-wild-series-android-exploits.pt-BR.md)
