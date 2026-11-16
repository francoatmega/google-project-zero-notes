# Detecting Kernel Memory Disclosure – Whitepaper

> **Detectando memory disclosure no kernel - whitepaper**

| Campo | Valor |
|---|---|
| Nº | 084 |
| Data | 2018-06-21 |
| Autor | Mateusz Jurczyk |
| Tamanho | ~288 palavras (~1 min de leitura) |
| Tags | `kernel`, `info leak`, `Bochspwn` |
| Link | https://projectzero.google/2018/06/detecting-kernel-memory-disclosure.html |

## Resumo

Anúncio do whitepaper sobre Bochspwn Reloaded, instrumentação no Bochs que detecta vazamento de memória não inicializada do kernel; 70+ bugs no Windows e 10+ no Linux.

## Tópicos para estudar

- [ ] Taint tracking de memória não inicializada
- [ ] Instrumentação dinâmica em emulador
- [ ] Kernel → user leaks

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Detecting Kernel Memory Disclosure with x86 Emulation and Taint Tracking](http://j00ru.vexillium.org/papers/2018/bochspwn_reloaded.pdf)

**Talk / Slides / Vídeo**

- [REcon Montreal](http://j00ru.vexillium.org/slides/2017/recon.pdf)
- [Black Hat USA](http://j00ru.vexillium.org/slides/2017/bhusa.pdf)
- [INFILTRATE](http://j00ru.vexillium.org/slides/2018/infiltrate.pdf)


---
[⬅ Voltar ao índice](../../README.md)
