# An iOS hacker tries Android

> **Um hacker de iOS tenta Android**

| Campo | Valor |
|---|---|
| Nº | 165 |
| Data | 2020-12-21 |
| Autor | Brandon Azad |
| Tamanho | ~13780 palavras (~60 min de leitura) |
| Tags | `Android`, `Samsung`, `kernel`, `NPU` |
| Link | https://projectzero.google/2020/12/an-ios-hacker-tries-android.html |

## Resumo

Brandon Azad explora bugs no driver NPU da Samsung (heap overflow e out-of-bounds addition) comparando técnicas de exploração Android vs. iOS: heap shaping, manipulação de stack e bypass de mitigações.

## Tópicos para estudar

- [ ] Driver NPU Samsung
- [ ] Diferenças de exploração iOS x Android
- [ ] Heap shaping no kernel Linux/Android
- [ ] Bypass de KASLR, PAN, CFI

<details><summary>Seções do post original</summary>

- The initial vulnerability report
- 🤖 📱 🧠 👓 🐛🐛
- The heap overflow
- The out-of-bounds addition
- "Hey Siri, how do I exploit Android?"
- Thought experiment: an iOS heap overflow
- Thought experiment: an iOS out-of-bounds addition
- Choosing a path
- Heap shaping
- Stack manipulation
- The write path
- Blocking problems
- Revisiting the read
- Revisiting the write
- Total meltdown
- Revisiting the write (again)
- Sizing the overflow
- Controlling the contents
- The ultimate ROP
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [IPC Voucher UaF Remote Jailbreak Stage 2 (EN)](http://blogs.360.cn/post/IPC%20Voucher%20UaF%20Remote%20Jailbreak%20Stage%202%20(EN).html)


## Posts do Project Zero citados neste post

- [069 — Exception-oriented exploitation on iOS](../2017/069-2017-04-exception-oriented-exploitation-on-ios.md)
- [142 — A survey of recent iOS kernel exploits](142-2020-06-a-survey-of-recent-ios-kernel-exploits.md)

---
[⬅ Voltar ao índice](../../README.md)
