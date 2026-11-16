# Mitigations are attack surface, too

> **Mitigações também são superfície de ataque**

| Campo | Valor |
|---|---|
| Nº | 137 |
| Data | 2020-02-12 |
| Autor | Jann Horn |
| Tamanho | ~5014 palavras (~22 min de leitura) |
| Tags | `Android`, `Samsung`, `kernel`, `PROCA` |
| Link | https://projectzero.google/2020/02/mitigations-are-attack-surface-too.html |

## Resumo

Bug de memory corruption em módulo de segurança da Samsung (PROCA) no kernel do Galaxy A50, com exploit (instável) e um infoleak antigo corrigido upstream mas não no device.

## Tópicos para estudar

- [ ] Modificações de vendor no kernel
- [ ] Race conditions e alargamento de janela
- [ ] Patches upstream não propagados

<details><summary>Seções do post original</summary>

- Vendor-specific kernel modifications
- Samsung's "Process Authenticator" (PROCA)
- The subsystem
- Two logic bugs
- A memory safety bug
- Becoming authenticated
- Basic race scenario
- Widening the race window
- An unfixed infoleak from September 2018
- Figuring out where preemption occurred
- Bypassing PAN using the direct mapping of a user page
- Spraying the heap
- Getting arbitrary read/write
- Doing something useful with the read/write
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [gave a talk about (YouTube)](https://youtube.com/watch?v=MIJL5wLUtKE)

**Blog post / Write-up**

- [The hashDoS attack at 28C3](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/events/4680.en.html)
- [What stable kernel should i use](http://www.kroah.com/log/blog/2018/08/24/what-stable-kernel-should-i-use/)


## Posts do Project Zero citados neste post

- [103 — Taking a page from the kernel's book: A TLB issue in mremap()](../2019/103-2019-01-taking-page-from-kernels-book-tlb-issue.md)
- [127 — Bad Binder: Android In-The-Wild Exploit](../2019/127-2019-11-bad-binder-android-in-wild-exploit.md)

---
[⬅ Voltar ao índice](../../README.md)
