# Attacking ECMAScript Engines with Redefinition

> **Atacando engines ECMAScript com redefinição**

| Campo | Valor |
|---|---|
| Nº | 032 |
| Data | 2015-08-17 |
| Autor | Natalie Silvanovich |
| Tamanho | ~2075 palavras (~9 min de leitura) |
| Tags | `JavaScript`, `Flash`, `bug class` |
| Link | https://projectzero.google/2015/08/attacking-ecmascript-engines-with.html |

## Resumo

Descreve a classe de bugs de "redefinição" em ECMAScript: código nativo assume que funções/propriedades se comportam de um jeito, mas o atacante pode redefini-las (valueOf, toString, proxies, watches, subclassing). 24 bugs no Flash.

## Tópicos para estudar

- [ ] Callbacks de usuário durante código nativo
- [ ] Conversion operators (valueOf/toString)
- [ ] Proxy objects e watches
- [ ] Use-after-free por side effects

<details><summary>Seções do post original</summary>

- ECMAScript Redefinition
- Past Redefinition Bugs
- Equality Operator
- CVE-2015-3077
- CVE-2015-0305
- Proxy Objects
- CVE-2015-0327
- Conversion Operators
- CVE-2015-3039
- Watches
- CVE-2015-3120
- CVE-2015-3119
- Subclassing
- Resolution Methods
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [R7 2015 04 disclosure mozilla firefox proxy prototype rce cve 2014 8636](https://community.rapid7.com/community/metasploit/blog/2015/03/23/r7-2015-04-disclosure-mozilla-firefox-proxy-prototype-rce-cve-2014-8636)
- [CVE-2015-0349](http://www.zerodayinitiative.com/advisories/ZDI-15-134/)


---
[⬅ Voltar ao índice](../../README.md)
