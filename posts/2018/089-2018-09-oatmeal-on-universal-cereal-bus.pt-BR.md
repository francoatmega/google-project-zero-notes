# 089 · OATmeal on the Universal Cereal Bus: Exploiting Android phones over USB

> **OATmeal na USB: explorando Android via USB**

🇺🇸 [Read in English](089-2018-09-oatmeal-on-universal-cereal-bus.md)

| | |
|---|---|
| **Data** | 2018-09-10 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~19 min (4364 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services), [Sistema de arquivos](../../TOPICS.pt-BR.md#components-filesystem), [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Técnicas** | [Cadeia completa de exploits](../../TOPICS.pt-BR.md#techniques-exploit-chain), [Escalada de privilégios](../../TOPICS.pt-BR.md#techniques-privesc) |
| **Palavras-chave** | `usb`, `vold`, `vfat`, `selinux`, `physical-access`, `zygote` |
| **CVEs** | [CVE-2018-9445](https://www.cve.org/CVERecord?id=CVE-2018-9445), [CVE-2018-9488](https://www.cve.org/CVERecord?id=CVE-2018-9488) |
| **Post original** | https://projectzero.google/2018/09/oatmeal-on-universal-cereal-bus.html |

## Resumo

Ataque físico via USB contra Pixel 2 bloqueado: bug em vold ao montar storage USB (vfat), seguido de cadeia por zygote → vold → init → kernel, lidando com SELinux.

## Checklist de estudo

- [ ] Superfície de USB em telefones bloqueados
- [ ] Dispositivo USB "camaleão" (mass storage)
- [ ] Cadeia de privilégios no Android
- [ ] SELinux e contextos

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>
- [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) — Curso passo a passo de exploração do kernel Linux com imagens QEMU: overflows, UAF, races, bypass de SMEP/SMAP/KPTI. <sub>curso · intermediário</sub>

<details><summary>Seções do post original</summary>

- The attack surface
- The bug (part 1): Determining partition attributes
- The bug (part 2): Mounting the filesystem
- Exploitation: Chameleonic USB mass storage
- Dealing with SELinux: Triggering the bug twice
- Injecting into zygote
- Crashing the system
- From zygote to vold
- From vold to init context
- From init context to the kernel
- Lessons learned

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Andrzej Pietrasiewicz's talk Make your own USB gadget](https://events.static.linuxfound.org/sites/events/files/slides/LinuxConNA-Make-your-own-USB-gadget-Andrzej.Pietrasiewicz.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/088-2018-08-the-problems-and-promise-of-webassembly.pt-BR.md) · [Próximo post →](../../posts/2018/090-2018-09-a-cache-invalidation-bug-in-linux.pt-BR.md)
