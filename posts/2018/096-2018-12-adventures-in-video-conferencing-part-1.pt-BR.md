# 096 · Adventures in Video Conferencing Part 1: The Wild World of WebRTC

> **Videoconferência Parte 1: WebRTC**

🇺🇸 [Read in English](096-2018-12-adventures-in-video-conferencing-part-1.md)

| | |
|---|---|
| **Data** | 2018-12-04 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~8 min (1867 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `webrtc`, `rtp`, `rtcp`, `signalling`, `video-conferencing` |
| **CVEs** | [CVE-2018-16071](https://www.cve.org/CVERecord?id=CVE-2018-16071), [CVE-2018-16083](https://www.cve.org/CVERecord?id=CVE-2018-16083), [CVE-2018-6129](https://www.cve.org/CVERecord?id=CVE-2018-6129), [CVE-2018-6130](https://www.cve.org/CVERecord?id=CVE-2018-6130), [CVE-2018-6155](https://www.cve.org/CVERecord?id=CVE-2018-6155), [CVE-2018-6156](https://www.cve.org/CVERecord?id=CVE-2018-6156), [CVE-2018-6157](https://www.cve.org/CVERecord?id=CVE-2018-6157) |
| **Série** | [Adventures in Video Conferencing](../../README.pt-BR.md#series-video-conferencing) — parte 1 de 5 · [próxima parte](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md) → |
| **Post original** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-1.html |

## Resumo

Início da série sobre a superfície de ataque de videoconferência: arquitetura, signalling e fuzzing de RTP no WebRTC.

## Checklist de estudo

- [ ] Arquitetura de videoconferência
- [ ] Signalling vs. mídia (RTP/RTCP)
- [ ] Fuzzing de RTP

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

## Leia depois (posts posteriores que citam este)

- [🔴 152 Explorando mensageiros Android com WebRTC parte 1](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.pt-BR.md "Explorando mensageiros Android com WebRTC parte 1")
- [🟡 173 The State of State Machines](../../posts/2021/173-2021-01-the-state-of-state-machines.pt-BR.md "The State of State Machines")
- [🟡 190 Zooming in on Zero-click Exploits](../../posts/2022/190-2022-01-zooming-in-on-zero-click-exploits.pt-BR.md "Zooming in on Zero-click Exploits")

<details><summary>Seções do post original</summary>

- Typical Video Conferencing Architecture
- WebRTC
- WebRTC Signalling
- RTP Fuzzing

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/095-2018-11-injecting-code-into-windows-protected.pt-BR.md) · [Próximo post →](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md)
