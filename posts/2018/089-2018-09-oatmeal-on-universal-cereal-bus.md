# OATmeal on the Universal Cereal Bus: Exploiting Android phones over USB

> **OATmeal na USB: explorando Android via USB**

| Campo | Valor |
|---|---|
| Nº | 089 |
| Data | 2018-09-10 |
| Autor | Jann Horn |
| Tamanho | ~4364 palavras (~19 min de leitura) |
| Tags | `Android`, `USB`, `vold`, `físico` |
| Link | https://projectzero.google/2018/09/oatmeal-on-universal-cereal-bus.html |

## Resumo

Ataque físico via USB contra Pixel 2 bloqueado: bug em vold ao montar storage USB (vfat), seguido de cadeia por zygote → vold → init → kernel, lidando com SELinux.

## Tópicos para estudar

- [ ] Superfície de USB em telefones bloqueados
- [ ] Dispositivo USB "camaleão" (mass storage)
- [ ] Cadeia de privilégios no Android
- [ ] SELinux e contextos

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Andrzej Pietrasiewicz's talk Make your own USB gadget](https://events.static.linuxfound.org/sites/events/files/slides/LinuxConNA-Make-your-own-USB-gadget-Andrzej.Pietrasiewicz.pdf)


---
[⬅ Voltar ao índice](../../README.md)
