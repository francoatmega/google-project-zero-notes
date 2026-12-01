# 036 · Enabling QR codes in Internet Explorer, or a story of a cross-platform memory disclosure

> **QR codes no IE: memory disclosure cross-platform via fontes**

🇺🇸 [Read in English](036-2015-09-enabling-qr-codes-in-internet-explorer.md)

| | |
|---|---|
| **Data** | 2015-09-14 |
| **Autor** | Mateusz Jurczyk |
| **Tempo de leitura** | ~22 min (5171 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows), [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Fontes](../../TOPICS.pt-BR.md#components-fonts), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory), [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass) |
| **Palavras-chave** | `type1`, `charstrings`, `internet-explorer`, `glyphs` |
| **CVEs** | [CVE-2015-0089](https://www.cve.org/CVERecord?id=CVE-2015-0089), [CVE-2015-0090](https://www.cve.org/CVERecord?id=CVE-2015-0090), [CVE-2015-0093](https://www.cve.org/CVERecord?id=CVE-2015-0093), [CVE-2015-1670](https://www.cve.org/CVERecord?id=CVE-2015-1670), [CVE-2015-2619](https://www.cve.org/CVERecord?id=CVE-2015-2619), [CVE-2015-3049](https://www.cve.org/CVERecord?id=CVE-2015-3049), [CVE-2015-3052](https://www.cve.org/CVERecord?id=CVE-2015-3052) |
| **Post original** | https://projectzero.google/2015/09/enabling-qr-codes-in-internet-explorer.html |

## Resumo

Jurczyk explora um bug de arrays transientes no interpretador Type 1 para vazar memória e desenhar os bits vazados como glifos (matriz de bits/QR code), lendo memória do IE via JavaScript.

## Checklist de estudo

- [ ] Uninitialized/transient arrays em Charstrings
- [ ] Exfiltrar bits renderizando glifos
- [ ] Ler memória do processo pelo DOM
- [ ] Info leak cross-platform

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>
- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Passo a passo detalhado de exploração de um bug de engine JS no Firefox, de primitivas até execução de código. <sub>leitura · intermediário</sub>

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")
- [🔴 031 One font vulnerability #3 - sandbox escape Windows 8.1 32-bit](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability #3 - sandbox escape Windows 8.1 32-bit")
- [🔴 034 One font vulnerability #4 - sandbox escape Windows 8.1 64-bit](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability #4 - sandbox escape Windows 8.1 64-bit")

## Leia depois (posts posteriores que citam este)

- [🟡 067 Notas sobre fuzzing do Uniscribe](../../posts/2017/067-2017-04-notes-on-windows-uniscribe-fuzzing.pt-BR.md "Notas sobre fuzzing do Uniscribe")

<details><summary>Seções do post original</summary>

- Transient arrays and the vulnerability
- Building the exploit font
- Extracting bits off 32-bit values
- Drawing the bit matrix
- Example results
- Disclosing Internet Explorer’s memory to Javascript
- Conclusion

</details>

## Referências externas citadas

**Blog post / write-up**

- [Chrome 37 beta directwrite on windows](http://blog.chromium.org/2014/07/chrome-37-beta-directwrite-on-windows.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md) · [Próximo post →](../../posts/2015/037-2015-09-stagefrightened.pt-BR.md)
