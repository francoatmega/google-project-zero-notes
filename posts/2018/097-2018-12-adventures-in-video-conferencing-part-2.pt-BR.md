# 097 · Adventures in Video Conferencing Part 2: Fun with FaceTime

> **Videoconferência Parte 2: FaceTime**

🇺🇸 [Read in English](097-2018-12-adventures-in-video-conferencing-part-2.md)

| | |
|---|---|
| **Data** | 2018-12-05 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~9 min (1967 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios), [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `facetime`, `call-replay`, `video-conferencing` |
| **CVEs** | [CVE-2018-4366](https://www.cve.org/CVERecord?id=CVE-2018-4366), [CVE-2018-4367](https://www.cve.org/CVERecord?id=CVE-2018-4367), [CVE-2018-4384](https://www.cve.org/CVERecord?id=CVE-2018-4384) |
| **Série** | [Adventures in Video Conferencing](../../README.pt-BR.md#series-video-conferencing) — parte 2 de 5 · ← [parte anterior](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md) · [próxima parte](../../posts/2018/098-2018-12-adventures-in-video-conferencing-part-3.pt-BR.md) → |
| **Post original** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-2.html |

## Resumo

Fuzzing do FaceTime (closed source) com replay de chamadas modificadas, encontrando bugs remotos.

## Checklist de estudo

- [ ] Fuzzing de binários fechados via hooks
- [ ] Replay de chamadas

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

## Leia antes

- [🟢 096 Videoconferência Parte 1: WebRTC](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md "Videoconferência Parte 1: WebRTC")

<details><summary>Seções do post original</summary>

- Fuzzing Set-up
- Call Replay
- Results

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [D2 Decoding an iOS Vulnerability Adam Donenfeld](https://gsec.hitb.org/materials/sg2018/D2%20-%20Decoding%20an%20iOS%20Vulnerability%20-%20Adam%20Donenfeld.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md) · [Próximo post →](../../posts/2018/098-2018-12-adventures-in-video-conferencing-part-3.pt-BR.md)
