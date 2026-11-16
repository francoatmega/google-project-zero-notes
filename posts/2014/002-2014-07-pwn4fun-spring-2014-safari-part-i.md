# pwn4fun Spring 2014 - Safari - Part I

> **pwn4fun 2014 Safari - Parte I (JavaScriptCore RCE)**

| Campo | Valor |
|---|---|
| Nº | 002 |
| Data | 2014-07-24 |
| Autor | Ian Beer |
| Tamanho | ~4148 palavras (~18 min de leitura) |
| Tags | `macOS`, `Safari`, `browser`, `JavaScriptCore`, `exploit` |
| Link | https://projectzero.google/2014/07/pwn4fun-spring-2014-safari-part-i_24.html |

## Resumo

Ian Beer descreve o exploit usado no pwn4fun (CanSecWest 2014) contra o Safari: um bug de truncamento de inteiro no JavaScriptCore transformado em cópias sem limite, leak de endereços, primitivas de alocação/liberação e execução de código via ROP dentro do renderer sandboxed.

## Tópicos para estudar

- [ ] Variant analysis: achar bugs novos a partir de patches antigos
- [ ] Integer truncation em LP64 e cópias unbounded
- [ ] Heap feng shui no WebKit/JSC
- [ ] Info leaks: base do WebCore e endereço de strings JS
- [ ] Construção de ROP payload no renderer

<details><summary>Seções do post original</summary>

- LP64
- Exploiting unbounded copies
- The heap
- Leaking useful addresses
- Allocation and free primitives
- Leaking useful things
- WebCore base address leak
- Arbitrary javascript string address leak
- Code execution
- ROP payload

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [immunityinc.com/infiltrate/archives/webkit_heap.pdf](https://immunityinc.com/infiltrate/archives/webkit_heap.pdf)
- [BH US 12 Serna Leak Era Slides](https://media.blackhat.com/bh-us-12/Briefings/Serna/BH_US_12_Serna_Leak_Era_Slides.pdf)

**Blog post / Write-up**

- [Pwning lulzand charity](http://www.pwn2own.com/2014/03/pwning-lulzand-charity/)
- [Heap feng shui](http://www.phreedom.org/research/heap-feng-shui/heap-feng-shui.html)


---
[⬅ Voltar ao índice](../../README.md)
