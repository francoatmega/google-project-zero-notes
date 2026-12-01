# 117 · Implant Teardown

> **Implant Teardown (implante iOS ITW)**

🇺🇸 [Read in English](117-2019-08-implant-teardown.md)

| | |
|---|---|
| **Data** | 2019-08-29 |
| **Autor** | Ian Beer |
| **Tempo de leitura** | ~14 min (3121 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Técnicas** | [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `implant`, `malware`, `exfiltration`, `keychain` |
| **Série** | [Cadeias de exploits iOS in-the-wild (2019)](../../README.pt-BR.md#series-ios-itw-2019) — parte 2 de 8 · ← [parte anterior](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.pt-BR.md) · [próxima parte](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.pt-BR.md) → |
| **Post original** | https://projectzero.google/2019/08/implant-teardown.html |

## Resumo

Engenharia reversa do implante instalado pelas cadeias iOS ITW: roda como root, exfiltra mensagens (WhatsApp, Telegram, iMessage), localização, keychain, sem persistência.

## Checklist de estudo

- [ ] Estrutura do implante e loop de comandos
- [ ] Exfiltração de dados de apps
- [ ] Impacto e ausência de indicadores

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — Os livros de referência e ferramentas (jtool) sobre internals e segurança de macOS/iOS. <sub>leitura · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>

## Leia antes

- [🟢 116 Mergulho profundo em cadeias de exploits iOS ITW (intro)](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.pt-BR.md "Mergulho profundo em cadeias de exploits iOS ITW (intro)")

## Leia depois (posts posteriores que citam este)

- [🔴 126 KTRW: construindo um iPhone depurável](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.pt-BR.md "KTRW: construindo um iPhone depurável")
- [🔴 164 Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.pt-BR.md "Odisseia de exploit iOS zero-click por proximidade de rádio (AWDL)")

<details><summary>Seções do post original</summary>

- Posted by Ian Beer, Project Zero
- Whatsapp
- Telegram
- iMessage
- Gmail
- Reversing
- Structure
- The command loop
- App contents
- Impact

</details>

## Referências externas citadas

**Blog post / write-up**

- [Get iphone location in ios without preference location services set to on](https://stackoverflow.com/questions/25608339/get-iphone-location-in-ios-without-preference-location-services-set-to-on)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/116-2019-08-a-very-deep-dive-into-ios-exploit.pt-BR.md) · [Próximo post →](../../posts/2019/118-2019-08-in-wild-ios-exploit-chain-1.pt-BR.md)
