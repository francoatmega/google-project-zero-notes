# 098 · Adventures in Video Conferencing Part 3: The Even Wilder World of WhatsApp

> **Videoconferência Parte 3: WhatsApp**

🇺🇸 [Read in English](098-2018-12-adventures-in-video-conferencing-part-3.md)

| | |
|---|---|
| **Data** | 2018-12-11 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~4 min (928 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android), [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `whatsapp`, `pjsip`, `rtp`, `video-conferencing` |
| **CVEs** | [CVE-2018-6344](https://www.cve.org/CVERecord?id=CVE-2018-6344) |
| **Série** | [Adventures in Video Conferencing](../../README.pt-BR.md#series-video-conferencing) — parte 3 de 5 · ← [parte anterior](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md) · [próxima parte](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md) → |
| **Post original** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-3.html |

## Resumo

Fuzzing do RTP do WhatsApp (baseado em PJSIP), com setup de replay e bugs encontrados.

## Checklist de estudo

- [ ] PJSIP e stacks de VoIP
- [ ] Fuzzing de mídia

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

## Leia antes

- [🟡 097 Videoconferência Parte 2: FaceTime](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md "Videoconferência Parte 2: FaceTime")

<details><summary>Seções do post original</summary>

- Fuzzing Set-up
- Replay Set-up
- Results

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/097-2018-12-adventures-in-video-conferencing-part-2.pt-BR.md) · [Próximo post →](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md)
