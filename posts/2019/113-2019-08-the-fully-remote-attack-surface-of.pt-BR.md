# 113 · The Fully Remote Attack Surface of the iPhone

> **Superfície de ataque totalmente remota do iPhone**

🇺🇸 [Read in English](113-2019-08-the-fully-remote-attack-surface-of.md)

| | |
|---|---|
| **Data** | 2019-08-07 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~19 min (4314 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Mensageiros e videochamadas](../../TOPICS.pt-BR.md#components-messaging), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Zero-click / remoto](../../TOPICS.pt-BR.md#techniques-zero-click), [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review) |
| **Palavras-chave** | `imessage`, `nskeyedarchiver`, `sms`, `mms`, `visual-voicemail` |
| **CVEs** | [CVE-2019-8613](https://www.cve.org/CVERecord?id=CVE-2019-8613), [CVE-2019-8624](https://www.cve.org/CVERecord?id=CVE-2019-8624), [CVE-2019-8626](https://www.cve.org/CVERecord?id=CVE-2019-8626), [CVE-2019-8646](https://www.cve.org/CVERecord?id=CVE-2019-8646), [CVE-2019-8647](https://www.cve.org/CVERecord?id=CVE-2019-8647), [CVE-2019-8661](https://www.cve.org/CVERecord?id=CVE-2019-8661), [CVE-2019-8662](https://www.cve.org/CVERecord?id=CVE-2019-8662), [CVE-2019-8663](https://www.cve.org/CVERecord?id=CVE-2019-8663) |
| **Post original** | https://projectzero.google/2019/08/the-fully-remote-attack-surface-of.html |

## Resumo

Natalie investiga a superfície sem interação do iPhone: SMS, MMS, Visual Voicemail, email e iMessage (NSKeyedArchiver), encontrando vários bugs sérios.

## Checklist de estudo

- [ ] Superfície zero-click
- [ ] iMessage e desserialização NSKeyedArchiver
- [ ] Visual Voicemail e MMS

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/iOS-messaging-tools](https://github.com/googleprojectzero/iOS-messaging-tools) — Ferramentas para pesquisar a superfície de ataque do iMessage (arquivado).

## Leia antes

- [🟢 107 Mensageiros Android: alguns bugs a menos de uma cadeia](../../posts/2019/107-2019-03-android-messaging-few-bugs-short-of.pt-BR.md "Mensageiros Android: alguns bugs a menos de uma cadeia")

## Leia depois (posts posteriores que citam este)

- [🟡 115 As muitas possibilidades do CVE-2019-8646](../../posts/2019/115-2019-08-the-many-possibilities-of-cve-2019-8646.pt-BR.md "As muitas possibilidades do CVE-2019-8646")
- [🔴 131 iPhone remoto parte 1: CVE-2019-8641 via iMessage](../../posts/2020/131-2020-01-remote-iphone-exploitation-part-1.pt-BR.md "iPhone remoto parte 1: CVE-2019-8641 via iMessage")
- [🟡 175 Um olhar no iMessage do iOS 14 (BlastDoor)](../../posts/2021/175-2021-01-a-look-at-imessage-in-ios-14.pt-BR.md "Um olhar no iMessage do iOS 14 (BlastDoor)")
- [🔴 193 FORCEDENTRY: sandbox escape](../../posts/2022/193-2022-03-forcedentry-sandbox-escape.pt-BR.md "FORCEDENTRY: sandbox escape")

<details><summary>Seções do post original</summary>

- SMS
- MMS
- Visual Voicemail
- Email
- iMessage
- Conclusion

</details>

## Referências externas citadas

**Paper / PDF**

- [OMTP VVM Specification v1 3 Final](http://www.omtp.org/OMTP_VVM_Specification_v1_3_Final.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2019/112-2019-05-trashing-flow-of-data.pt-BR.md) · [Próximo post →](../../posts/2019/114-2019-08-down-rabbit-hole.pt-BR.md)
