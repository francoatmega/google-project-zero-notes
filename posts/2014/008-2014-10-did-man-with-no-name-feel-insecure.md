# Did the “Man With No Name” Feel Insecure?

> **CVE-2014-3196 - objetos sem nome no Windows (Chrome)**

| Campo | Valor |
|---|---|
| Nº | 008 |
| Data | 2014-10-20 |
| Autor | James Forshaw |
| Tamanho | ~1611 palavras (~7 min de leitura) |
| Tags | `Windows`, `Chrome`, `sandbox`, `kernel objects` |
| Link | https://projectzero.google/2014/10/did-man-with-no-name-feel-insecure.html |

## Resumo

James Forshaw analisa um bug no Chrome para Windows ligado a seções de memória compartilhada sem nome e às permissões de objetos do kernel, revelando um detalhe pouco conhecido de segurança do Object Manager que permitia parte de uma cadeia de sandbox escape.

## Tópicos para estudar

- [ ] Object Manager do Windows e objetos nomeados vs. sem nome
- [ ] Security descriptors e handles duplicados
- [ ] Sandbox do Chrome no Windows
- [ ] Primeira etapa de uma cadeia de sandbox escape

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Tale of two pwnies part 2](http://blog.chromium.org/2012/06/tale-of-two-pwnies-part-2.html)


---
[⬅ Voltar ao índice](../../README.md)
