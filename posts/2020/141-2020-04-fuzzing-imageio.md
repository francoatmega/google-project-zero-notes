# Fuzzing ImageIO

> **Fuzzing do ImageIO**

| Campo | Valor |
|---|---|
| Nº | 141 |
| Data | 2020-04-28 |
| Autor | Samuel Groß |
| Tamanho | ~2152 palavras (~9 min de leitura) |
| Tags | `iOS`, `macOS`, `ImageIO`, `fuzzing` |
| Link | https://projectzero.google/2020/04/fuzzing-imageio.html |

## Resumo

Fuzzing de parsers de imagem do ImageIO da Apple (alcançáveis zero-click via mensageiros), com bugs encontrados inclusive no OpenEXR.

## Tópicos para estudar

- [ ] ImageIO como superfície zero-click
- [ ] Fuzzing de código fechado
- [ ] OpenEXR

<details><summary>Seções do post original</summary>

- Introduction
- An Introduction to ImageIO.framework
- Fuzzing Closed Source Image Parsers
- OpenEXR
- Recommendations
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Full-speed Fuzzing: Reducing Fuzzing Overhead through Coverage-guided Tracing](https://arxiv.org/abs/1812.11875)
- [19 Kyoto Fuzzing Binaries using Dynamic Instrumentation](https://project.inria.fr/FranceJapanICST/files/2019/04/19-Kyoto-Fuzzing_Binaries_using_Dynamic_Instrumentation.pdf)

**Talk / Slides / Vídeo**

- [instrumentation (YouTube)](https://youtu.be/fTNzylTMYks)

**Blog post / Write-up**

- [Hacking whatsapp gif rce](https://awakened1712.github.io/hacking/hacking-whatsapp-gif-rce/)
- [Cve 2019 11931](https://www.facebook.com/security/advisories/cve-2019-11931)


## Posts do Project Zero citados neste post

- [131 — Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641](131-2020-01-remote-iphone-exploitation-part-1.md)

---
[⬅ Voltar ao índice](../../README.md)
