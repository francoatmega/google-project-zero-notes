# Simple macOS kernel extension fuzzing in userspace with IDA and TinyInst

> **Fuzzing de kexts macOS em userspace com IDA e TinyInst**

| Campo | Valor |
|---|---|
| Nº | 226 |
| Data | 2024-11-21 |
| Autor | Ivan Fratric |
| Tamanho | ~2494 palavras (~11 min de leitura) |
| Tags | `macOS`, `kext`, `fuzzing`, `TinyInst` |
| Link | https://projectzero.google/2024/11/simple-macos-kernel-extension-fuzzing.html |

## Resumo

Extrai código de kext (AppleAVD) e roda em userspace com módulo TinyInst customizado para fuzzar parsing AV1, com bugs encontrados.

## Tópicos para estudar

- [ ] Extrair e carregar código de kernel
- [ ] Módulos TinyInst
- [ ] Fuzzing de parsing de vídeo

<details><summary>Seções do post original</summary>

- Extracting kernel extension code
- Loading and running
- Writing a custom TinyInst module
- Fuzzing and findings
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Cinema time!](https://2022.hexacon.fr/slides/hexacon2022_AppleAVD.pdf)
- [KextFuzz](https://www.usenix.org/conference/usenixsecurity23/presentation/yin)

**Blog post / Write-up**

- [Fairplay research](https://github.com/pwn0rz/fairplay_research)
- [Pishi](https://r00tkitsmm.github.io/fuzzing/2024/11/08/Pishi.html)


---
[⬅ Voltar ao índice](../../README.md)
