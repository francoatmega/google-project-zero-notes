# 032 · Attacking ECMAScript Engines with Redefinition

> **Atacando engines ECMAScript com redefinição**

🇺🇸 [Read in English](032-2015-08-attacking-ecmascript-engines-with.md)

| | |
|---|---|
| **Data** | 2015-08-17 |
| **Autor** | Natalie Silvanovich |
| **Tempo de leitura** | ~9 min (2075 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free), [Type confusion](../../TOPICS.pt-BR.md#bug_classes-type-confusion) |
| **Técnicas** | [Revisão / auditoria de código](../../TOPICS.pt-BR.md#techniques-code-review), [Variant analysis](../../TOPICS.pt-BR.md#techniques-variant-analysis) |
| **Palavras-chave** | `ecmascript`, `redefinition`, `valueof`, `proxies`, `flash`, `bug-class` |
| **CVEs** | [CVE-2013-0765](https://www.cve.org/CVERecord?id=CVE-2013-0765), [CVE-2015-0305](https://www.cve.org/CVERecord?id=CVE-2015-0305), [CVE-2015-0327](https://www.cve.org/CVERecord?id=CVE-2015-0327), [CVE-2015-3039](https://www.cve.org/CVERecord?id=CVE-2015-3039), [CVE-2015-3077](https://www.cve.org/CVERecord?id=CVE-2015-3077), [CVE-2015-3119](https://www.cve.org/CVERecord?id=CVE-2015-3119), [CVE-2015-3120](https://www.cve.org/CVERecord?id=CVE-2015-3120), [CVE-2015-5119](https://www.cve.org/CVERecord?id=CVE-2015-5119) |
| **Post original** | https://projectzero.google/2015/08/attacking-ecmascript-engines-with.html |

## Resumo

Descreve a classe de bugs de "redefinição" em ECMAScript: código nativo assume que funções/propriedades se comportam de um jeito, mas o atacante pode redefini-las (valueOf, toString, proxies, watches, subclassing). 24 bugs no Flash.

## Checklist de estudo

- [ ] Callbacks de usuário durante código nativo
- [ ] Conversion operators (valueOf/toString)
- [ ] Proxy objects e watches
- [ ] Use-after-free por side effects

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Introdução em três partes a internals do V8, TurboFan e exploração de um bug real de JIT. <sub>leitura · intermediário</sub>
- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Programa do Google de exploração do V8; as submissões passadas são exploits reais de JIT/renderer para estudar. <sub>CTF / wargame · avançado</sub>

## Leia depois (posts posteriores que citam este)

- [🟡 039 Revisitando Apple IPC (1): Distributed Objects](../../posts/2015/039-2015-09-revisiting-apple-ipc-1-distributed.pt-BR.md "Revisitando Apple IPC (1): Distributed Objects")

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

## Referências externas citadas

**Blog post / write-up**

- [R7 2015 04 disclosure mozilla firefox proxy prototype rce cve 2014 8636](https://community.rapid7.com/community/metasploit/blog/2015/03/23/r7-2015-04-disclosure-mozilla-firefox-proxy-prototype-rce-cve-2014-8636)
- [CVE-2015-0349](http://www.zerodayinitiative.com/advisories/ZDI-15-134/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md) · [Próximo post →](../../posts/2015/033-2015-08-three-bypasses-and-fix-for-one-of.pt-BR.md)
