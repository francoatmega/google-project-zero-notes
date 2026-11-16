# Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure

> **QR codes no IE: memory disclosure cross-platform via fontes**

| Campo | Valor |
|---|---|
| Nº | 036 |
| Data | 2015-09-14 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~5171 palavras (~22 min de leitura) |
| Tags | `fonts`, `info leak`, `IE`, `Windows` |
| Link | https://projectzero.google/2015/09/enabling-qr-codes-in-internet-explorer.html |

## Resumo

Jurczyk explora um bug de arrays transientes no interpretador Type 1 para vazar memória e desenhar os bits vazados como glifos (matriz de bits/QR code), lendo memória do IE via JavaScript.

## Tópicos para estudar

- [ ] Uninitialized/transient arrays em Charstrings
- [ ] Exfiltrar bits renderizando glifos
- [ ] Ler memória do processo pelo DOM
- [ ] Info leak cross-platform

<details><summary>Seções do post original</summary>

- Transient arrays and the vulnerability
- Building the exploit font
- Extracting bits off 32-bit values
- Drawing the bit matrix
- Example results
- Disclosing Internet Explorer’s memory to Javascript
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Chrome 37 beta directwrite on windows](http://blog.chromium.org/2014/07/chrome-37-beta-directwrite-on-windows.html)


## Posts do Project Zero citados neste post

- [029 — One font vulnerability to rule them all #1: Introducing the BLEND vulnerability](029-2015-07-one-font-vulnerability-to-rule-them-all.md)
- [031 — One font vulnerability to rule them all #3: Windows 8.1 32-bit sandbox escape exploitation](031-2015-08-one-font-vulnerability-to-rule-them-all.md)
- [034 — One font vulnerability to rule them all #4: Windows 8.1 64-bit sandbox escape exploitation](034-2015-08-one-font-vulnerability-to-rule-them-all.md)

---
[⬅ Voltar ao índice](../../README.md)
