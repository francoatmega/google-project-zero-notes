# A cache invalidation bug in Linux memory management

> **Bug de invalidação de cache na gerência de memória do Linux**

| Campo | Valor |
|---|---|
| Nº | 090 |
| Data | 2018-09-26 |
| Autor | Jann Horn |
| Tamanho | ~4028 palavras (~18 min de leitura) |
| Tags | `Linux kernel`, `UAF`, `VMA`, `mm` |
| Link | https://projectzero.google/2018/09/a-cache-invalidation-bug-in-linux.html |

## Resumo

Exploração do CVE-2018-17182 (vmacache sequence number overflow) causando UAF em VMAs, com leak via dmesg e JOP.

## Tópicos para estudar

- [ ] vmacache e sequence numbers
- [ ] UAF de VMA
- [ ] Leaks via dmesg/WARN
- [ ] JOP no kernel

<details><summary>Seções do post original</summary>

- The bug
- Reachability and Impact
- BUG_ON(), WARN_ON_ONCE(), and dmesg
- The exploit: Incrementing the sequence number
- The exploit: Replacing the VMA
- The exploit: Leaking pointers from dmesg
- The exploit: JOP (the boring part)
- Fix timeline
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [CVE 2018 17182](https://people.canonical.com/~ubuntu-security/cve/2018/CVE-2018-17182.html)


---
[⬅ Voltar ao índice](../../README.md)
