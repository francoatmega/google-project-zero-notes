# More Mac OS X and iPhone sandbox escapes and kernel bugs

> **Mais sandbox escapes e bugs de kernel OS X/iOS**

| Campo | Valor |
|---|---|
| Nº | 007 |
| Data | 2014-10-01 |
| Autor | Ian Beer |
| Tamanho | ~637 palavras (~3 min de leitura) |
| Tags | `macOS`, `iOS`, `kernel`, `IOKit`, `KASLR` |
| Link | https://projectzero.google/2014/10/more-mac-os-x-and-iphone-sandbox.html |

## Resumo

Resumo de bugs corrigidos no OS X 10.9.5/iOS 8 encontrados por auditoria manual de código e análise binária: bypass de KASLR por baixa randomização, bugs em IOKit e escapes de sandbox. Cada item linka o PoC no tracker.

## Tópicos para estudar

- [ ] KASLR bypass por randomização insuficiente do heap inicial
- [ ] Bugs de drivers IOKit acessíveis do sandbox
- [ ] Auditoria manual de código vs. análise binária
- [ ] Uso de PoCs públicos para estudo

---
[⬅ Voltar ao índice](../../README.md)
