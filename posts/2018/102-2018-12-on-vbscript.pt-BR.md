# 102 · On VBScript

> **Sobre o VBScript**

🇺🇸 [Read in English](102-2018-12-on-vbscript.md)

| | |
|---|---|
| **Data** | 2018-12-19 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~12 min (2711 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Engine JavaScript / JIT](../../TOPICS.pt-BR.md#components-js-engine), [Navegador](../../TOPICS.pt-BR.md#components-browser) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds), [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing) |
| **Palavras-chave** | `vbscript`, `internet-explorer`, `domato` |
| **CVEs** | [CVE-2018-8174](https://www.cve.org/CVERecord?id=CVE-2018-8174), [CVE-2018-8373](https://www.cve.org/CVERecord?id=CVE-2018-8373) |
| **Post original** | https://projectzero.google/2018/12/on-vbscript.html |

## Resumo

Mesmo desabilitado por padrão no IE, o VBScript seguiu sendo usado em 0-days ITW. Ivan Fratric fuzza o engine VBScript com o Domato e discute bugs encontrados e por que essa superfície continua relevante.

## Checklist de estudo

- [ ] Superfície do VBScript no Windows
- [ ] Fuzzing baseado em gramática de linguagens de script
- [ ] 0-days ITW em engines legados

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [The Fuzzing Book](https://www.fuzzingbook.org/) — Livro interativo sobre fuzzing por gramática, coverage-guided e por busca — a teoria por trás do Domato e do Fuzzilli. <sub>curso · intermediário</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — Paper fundamental do saelo sobre internals do JavaScriptCore e o padrão de exploração addrof/fakeobj. <sub>leitura · intermediário</sub>
- [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) — Lista curada de write-ups, desafios de CTF e ferramentas de exploração de navegadores (V8, JSC, SpiderMonkey). <sub>leitura · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/domato](https://github.com/googleprojectzero/domato) — Fuzzer de DOM baseado em gramáticas, também usado para VBScript e outras linguagens.

## Leia antes

- [🔴 080 aPAColypse now: WPAD/PAC e JScript no Windows 10](../../posts/2017/080-2017-12-apacolypse-now-exploiting-windows-10-in.pt-BR.md "aPAColypse now: WPAD/PAC e JScript no Windows 10")

## Referências externas citadas

**Blog post / write-up**

- [Update disabling vbscript internet explorer 11](https://blogs.windows.com/msedgedev/2017/07/07/update-disabling-vbscript-internet-explorer-11/#rwFwvJ9JSX18pj2h.97)
- [Use after free uaf vulnerability cve 2018 8373 in vbscript engine affects internet explorer to run shellcode](https://blog.trendmicro.com/trendlabs-security-intelligence/use-after-free-uaf-vulnerability-cve-2018-8373-in-vbscript-engine-affects-internet-explorer-to-run-shellcode/)
- [Its time to terminate the terminator](https://www.thezdi.com/blog/2018/5/15/its-time-to-terminate-the-terminator)
- [From a patched itw 0day to remote code execution part i from patch to new 0day](http://blogs.360.cn/post/from-a-patched-itw-0day-to-remote-code-execution-part-i-from-patch-to-new-0day.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2018/101-2018-12-searching-statically-linked-vulnerable.pt-BR.md) · [Próximo post →](../../posts/2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.pt-BR.md)
