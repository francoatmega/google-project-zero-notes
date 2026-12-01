# 004 · What does a pointer look like, anyway?

> **Como um ponteiro "se parece" (leak via imagem no Flash)**

🇺🇸 [Read in English](004-2014-08-what-does-pointer-look-like-anyway.md)

| | |
|---|---|
| **Data** | 2014-08-21 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~3 min (731 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Memória não inicializada](../../TOPICS.pt-BR.md#bug_classes-uninitialized-memory), [Vazamento de informação](../../TOPICS.pt-BR.md#bug_classes-info-leak) |
| **Técnicas** | [Bypass de ASLR](../../TOPICS.pt-BR.md#techniques-aslr-bypass) |
| **Palavras-chave** | `flash`, `actionscript`, `image-decoding` |
| **CVEs** | [CVE-2014-0540](https://www.cve.org/CVERecord?id=CVE-2014-0540), [CVE-2014-0542](https://www.cve.org/CVERecord?id=CVE-2014-0542), [CVE-2014-0543](https://www.cve.org/CVERecord?id=CVE-2014-0543), [CVE-2014-0544](https://www.cve.org/CVERecord?id=CVE-2014-0544), [CVE-2014-0545](https://www.cve.org/CVERecord?id=CVE-2014-0545) |
| **Post original** | https://projectzero.google/2014/08/what-does-pointer-look-like-anyway.html |

## Resumo

Mostra bugs de pixels não inicializados em decodificadores de imagem do Flash que vazam memória, e como visualizar a memória vazada como imagem para reconhecer ponteiros e defeitar ASLR.

## Checklist de estudo

- [ ] Uninitialized memory em decodificação de imagem
- [ ] Memory disclosure para bypass de ASLR
- [ ] Reconhecimento visual de padrões de ponteiros
- [ ] APIs ActionScript para ler pixels de canvas

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) — Curso universitário (slides + labs) cobrindo memory corruption, ROP, heap e noções de kernel. <sub>curso · iniciante</sub>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2014/003-2014-07-mac-os-x-and-iphone-sandbox-escapes.pt-BR.md) · [Próximo post →](../../posts/2014/005-2014-08-the-poisoned-nul-byte-2014-edition.pt-BR.md)
