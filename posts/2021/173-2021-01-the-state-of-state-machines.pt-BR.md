# 173 · The State of State Machines

> **The State of State Machines**

🇺🇸 [Read in English](173-2021-01-the-state-of-state-machines.md)

| | |
|---|---|
| **Data** | 2021-01-19 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~16 min (3789 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug) |
| **Palavras-chave** | `webrtc`, `signalling`, `state-machines`, `signal`, `duo`, `messenger`, `privacy` |
| **Post original** | https://projectzero.google/2021/01/the-state-of-state-machines.html |

## Resumo

Bugs de máquina de estados em sinalização de chamadas (Signal, Duo, Messenger, JioChat, Mocha) que permitiam transmitir áudio/vídeo do chamado sem que ele atendesse.

## Checklist de estudo

- [ ] Signalling e state machines
- [ ] Bugs lógicos em WebRTC
- [ ] Impacto de privacidade

## Leia antes

- [🟢 096 Videoconferência Parte 1: WebRTC](../../posts/2018/096-2018-12-adventures-in-video-conferencing-part-1.pt-BR.md "Videoconferência Parte 1: WebRTC")
- [🔴 152 Explorando mensageiros Android com WebRTC parte 1](../../posts/2020/152-2020-08-exploiting-android-messengers-part-1.pt-BR.md "Explorando mensageiros Android com WebRTC parte 1")
- [🟢 155 Explorando mensageiros Android com WebRTC parte 3](../../posts/2020/155-2020-08-exploiting-android-messengers-part-3.pt-BR.md "Explorando mensageiros Android com WebRTC parte 3")

<details><summary>Seções do post original</summary>

- WebRTC and State Machines
- Signal Messenger
- JioChat and Mocha
- Duo
- Facebook Messenger
- Other Applications
- Discussion
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Video engineering](https://engineering.fb.com/2020/12/21/video-engineering/rsys/)
- [Under the hood building and open sourcing fbthrift](https://engineering.fb.com/2014/02/20/open-source/under-the-hood-building-and-open-sourcing-fbthrift/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2021/172-2021-01-hunting-for-bugs-in-windows-mini-filter.pt-BR.md) · [Próximo post →](../../posts/2021/174-2021-01-windows-exploitation-tricks-trapping.pt-BR.md)
