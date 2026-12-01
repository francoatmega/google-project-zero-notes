# 107 · Android Messaging: A Few Bugs Short of a Chain

> **Mensageiros Android: alguns bugs a menos de uma cadeia**

🇺🇸 [Read in English](107-2019-03-android-messaging-few-bugs-short-of.md)

| | |
|---|---|
| **Data** | 2019-03-07 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~8 min (1773 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `messages`, `gmail`, `outlook`, `whatsapp`, `telegram`, `signal`, `negative-results` |
| **Post original** | https://projectzero.google/2019/03/android-messaging-few-bugs-short-of.html |

## Resumo

Pesquisa em clientes de mensagens/email Android (Messages, Gmail, Outlook, WhatsApp, Telegram, Signal) que achou bugs mas não fechou uma cadeia; discute como escolhas de design afetam segurança.

## Checklist de estudo

- [ ] Superfície de mensageiros Android
- [ ] Design choices e segurança
- [ ] Publicar pesquisas que não deram certo

## Leia antes

- [🟢 099 Videoconferência Parte 4: o que não deu certo no WhatsApp](../../posts/2018/099-2018-12-adventures-in-video-conferencing-part-4.pt-BR.md "Videoconferência Parte 4: o que não deu certo no WhatsApp")

## Leia depois (posts posteriores que citam este)

- [🟡 113 Superfície de ataque totalmente remota do iPhone](../../posts/2019/113-2019-08-the-fully-remote-attack-surface-of.pt-BR.md "Superfície de ataque totalmente remota do iPhone")

<details><summary>Seções do post original</summary>

- Messages
- Gmail
- Outlook
- Facebook Messenger
- WhatsApp
- Telegram
- Signal

</details>

## Referências externas citadas

**Paper / PDF**

- [OMTP VVM Specification v1 3 Final](http://www.omtp.org/OMTP_VVM_Specification_v1_3_Final.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/106-2019-02-the-curious-case-of-convexity-confusion.pt-BR.md) · [Próximo post →](../../posts/2019/108-2019-03-windows-kernel-logic-bug-class-access.pt-BR.md)
