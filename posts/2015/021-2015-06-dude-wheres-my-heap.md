# Dude, where’s my heap?

> **Dude, where's my heap? (bypass de High Entropy ASLR)**

| Campo | Valor |
|---|---|
| Nº | 021 |
| Data | 2015-06-15 |
| Autor | Ivan Fratric |
| Tamanho | ~2380 palavras (~10 min de leitura) |
| Tags | `Windows`, `IE`, `ASLR`, `heap spray` |
| Link | https://projectzero.google/2015/06/dude-wheres-my-heap.html |

## Resumo

Ivan Fratric mostra como contornar a High Entropy Bottom-Up Randomization do Windows 8 no Internet Explorer 64-bit e voltar a ter heap spray em endereço previsível.

## Tópicos para estudar

- [ ] Heap spraying em browsers
- [ ] High Entropy ASLR no Windows 64-bit
- [ ] Bypass para obter endereços previsíveis
- [ ] Resposta do vendor e colisão de bugs

<details><summary>Seções do post original</summary>

- The Issue
- Description of the Exploit
- Reproducing the Issue
- Vendor response
- Potential collision with HP Security Research
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [High Entropy Bottom-Up Randomization](https://media.blackhat.com/bh-us-12/Briefings/M_Miller/BH_US_12_Miller_Exploit_Mitigation_Slides.pdf)

**Blog post / Write-up**

- [MemoryProtector](http://blog.fortinet.com/post/is-use-after-free-exploitation-dead-the-new-ie-memory-protector-will-tell-you)
- [Web performance when millisecond resolution just isn t enough](http://blogs.msdn.com/b/ie/archive/2012/10/19/web-performance-when-millisecond-resolution-just-isn-t-enough.aspx)


---
[⬅ Voltar ao índice](../../README.md)
