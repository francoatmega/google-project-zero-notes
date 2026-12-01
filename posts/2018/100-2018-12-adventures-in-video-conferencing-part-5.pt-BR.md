# 100 · Adventures in Video Conferencing Part 5: Where Do We Go from Here?

> **Videoconferência Parte 5: e agora?**

🇺🇸 [Read in English](100-2018-12-adventures-in-video-conferencing-part-5.md)

| | |
|---|---|
| **Data** | 2018-12-13 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~5 min (1064 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `video-conferencing`, `recommendations` |
| **Série** | [Adventures in Video Conferencing](../../README.pt-BR.md#series-video-conferencing) — parte 5 de 5 · ← [parte anterior](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md) |
| **Post original** | https://projectzero.google/2018/12/adventures-in-video-conferencing-part-5.html |

## Resumo

Conclusão: 11 bugs em WebRTC, FaceTime e WhatsApp, a maioria com <15 min de fuzzing de RTP; recomendações e ferramentas para desenvolvedores.

## Checklist de estudo

- [ ] Por que bugs de videoconferência são rasos
- [ ] Ferramentas de teste
- [ ] Recomendações para devs

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>

## Leia antes

- [🟢 099 Videoconferência Parte 4: o que não deu certo no WhatsApp](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md "Videoconferência Parte 4: o que não deu certo no WhatsApp")

<details><summary>Seções do post original</summary>

- WebRTC Bug Reporting
- Video Conferencing Test Tools
- Video Conferencing Standards
- The Scope of Video Conferencing
- Recommendations for Developers
- Tools
- Conclusion

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md) · [Próximo post →](../../posts/2018/101-2018-12-searching-statically-linked-vulnerable.pt-BR.md)
