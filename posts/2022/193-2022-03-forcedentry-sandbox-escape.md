# FORCEDENTRY: Sandbox Escape

> **FORCEDENTRY: sandbox escape**

| Campo | Valor |
|---|---|
| Nº | 193 |
| Data | 2022-03-31 |
| Autor | Ian Beer |
| Tamanho | ~3223 palavras (~14 min de leitura) |
| Tags | `iOS`, `NSExpression`, `NSPredicate`, `ITW` |
| Link | https://projectzero.google/2022/03/forcedentry-sandbox-escape.html |

## Resumo

Segunda parte: escape do sandbox via NSPredicate/NSExpression e NSXPC, permitindo avaliar código arbitrário em processo fora do IMTranscoderAgent.

## Tópicos para estudar

- [ ] NSPredicate/NSExpression como linguagem
- [ ] NSXPC
- [ ] Lógica em vez de memory corruption

<details><summary>Seções do post original</summary>

- An observation
- NSExpression NSPredicate NSExpression
- A tale of two parts
- Covering tracks
- NSXPC
- Grep to the rescue
- Parsing vs Evaluation
- Old techniques, new tricks
- Finding a voice
- Predicated Sections
- Payload 2
- Expression 1
- Expression 2
- Expression 3
- Expression 4
- Expression 5
- Expression 6
- End of the line
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Login summer19 03 serebryany](https://www.usenix.org/system/files/login/articles/login_summer19_03_serebryany.pdf)

**Blog post / Write-up**

- [See no eval runtime code execution objc](https://blog.chichou.me/2021/01/16/see-no-eval-runtime-code-execution-objc/)


## Posts do Project Zero citados neste post

- [113 — The Fully Remote Attack Surface of the iPhone](../2019/113-2019-08-the-fully-remote-attack-surface-of.md)
- [133 — Remote iPhone Exploitation Part 3: From Memory Corruption to JavaScript and Back -- Gaining Code Execution](../2020/133-2020-01-remote-iphone-exploitation-part-3.md)
- [189 — A deep dive into an NSO zero-click iMessage exploit: Remote Code Execution](../2021/189-2021-12-a-deep-dive-into-nso-zero-click.md)

---
[⬅ Voltar ao índice](../../README.md)
