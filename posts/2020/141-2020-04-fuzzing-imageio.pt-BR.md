# 141 · Fuzzing ImageIO

> **Fuzzing do ImageIO**

🇺🇸 [Read in English](141-2020-04-fuzzing-imageio.md)

| | |
|---|---|
| **Data** | 2020-04-28 |
| **Autor** | Samuel Groß |
| **Tempo de leitura** | ~9 min (2152 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios), [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click) |
| **Palavras-chave** | `imageio`, `openexr`, `image-parsers`, `closed-source-fuzzing` |
| **CVEs** | [CVE-2020-11760](https://www.cve.org/CVERecord?id=CVE-2020-11760), [CVE-2020-11762](https://www.cve.org/CVERecord?id=CVE-2020-11762), [CVE-2020-11763](https://www.cve.org/CVERecord?id=CVE-2020-11763), [CVE-2020-11764](https://www.cve.org/CVERecord?id=CVE-2020-11764), [CVE-2020-3826](https://www.cve.org/CVERecord?id=CVE-2020-3826), [CVE-2020-3827](https://www.cve.org/CVERecord?id=CVE-2020-3827), [CVE-2020-3878](https://www.cve.org/CVERecord?id=CVE-2020-3878), [CVE-2020-3880](https://www.cve.org/CVERecord?id=CVE-2020-3880) |
| **Post original** | https://projectzero.google/2020/04/fuzzing-imageio.html |

## Resumo

Fuzzing de parsers de imagem do ImageIO da Apple (alcançáveis zero-click via mensageiros), com bugs encontrados inclusive no OpenEXR.

## Checklist de estudo

- [ ] ImageIO como superfície zero-click
- [ ] Fuzzing de código fechado
- [ ] OpenEXR

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

## Leia antes

- [🔴 131 iPhone remoto parte 1: CVE-2019-8641 via iMessage](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.pt-BR.md "iPhone remoto parte 1: CVE-2019-8641 via iMessage")

## Leia depois (posts posteriores que citam este)

- [🔴 189 NSO zero-click iMessage (FORCEDENTRY): RCE](../../posts/2021/189-2021-12-a-deep-dive-into-nso-zero-click.pt-BR.md "NSO zero-click iMessage (FORCEDENTRY): RCE")

<details><summary>Seções do post original</summary>

- Introduction
- An Introduction to ImageIO.framework
- Fuzzing Closed Source Image Parsers
- OpenEXR
- Recommendations
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [Full-speed Fuzzing: Reducing Fuzzing Overhead through Coverage-guided Tracing](https://arxiv.org/abs/1812.11875)
- [19 Kyoto Fuzzing Binaries using Dynamic Instrumentation](https://project.inria.fr/FranceJapanICST/files/2019/04/19-Kyoto-Fuzzing_Binaries_using_Dynamic_Instrumentation.pdf)

**Talk / slides / vídeo**

- [instrumentation (YouTube)](https://youtu.be/fTNzylTMYks)

**Blog post / write-up**

- [Hacking whatsapp gif rce](https://awakened1712.github.io/hacking/hacking-whatsapp-gif-rce/)
- [Cve 2019 11931](https://www.facebook.com/security/advisories/cve-2019-11931)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.pt-BR.md) · [Próximo post →](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md)
