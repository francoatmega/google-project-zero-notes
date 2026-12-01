# 226 · Simple macOS kernel extension fuzzing in userspace with IDA and TinyInst

> **Fuzzing de kexts macOS em userspace com IDA e TinyInst**

🇺🇸 [Read in English](226-2024-11-simple-macos-kernel-extension-fuzzing.md)

| | |
|---|---|
| **Data** | 2024-11-21 |
| **Autor** | Ivan Fratric |
| **Tempo de leitura** | ~10 min (2405 palavras) |
| **Tipo** | Fuzzing e ferramentas |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [macOS](../../TOPICS.pt-BR.md#platforms-macos) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Parsing de mídia e imagens](../../TOPICS.pt-BR.md#components-media) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Fuzzing](../../TOPICS.pt-BR.md#techniques-fuzzing), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `kext`, `appleavd`, `tinyinst`, `ida`, `av1` |
| **Post original** | https://projectzero.google/2024/11/simple-macos-kernel-extension-fuzzing.html |

## Resumo

Extrai código de kext (AppleAVD) e roda em userspace com módulo TinyInst customizado para fuzzar parsing AV1, com bugs encontrados.

## Checklist de estudo

- [ ] Extrair e carregar código de kernel
- [ ] Módulos TinyInst
- [ ] Fuzzing de parsing de vídeo

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — Fuzzing contínuo para projetos open source; ler os fuzz targets é ótimo para aprender a desenhar harnesses. <sub>ferramenta · intermediário</sub>
- [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) — Dez exercícios que reproduzem CVEs reais com AFL++ (bibliotecas, parsers, kernel), cada um com solução. <sub>lab · iniciante</sub>
- [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) — Tutorial prático curto para escrever fuzz targets in-process com libFuzzer e sanitizers. <sub>lab · iniciante</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/TinyInst](https://github.com/googleprojectzero/TinyInst) — Biblioteca leve de instrumentação dinâmica usada para coletar cobertura de código fechado.

<details><summary>Seções do post original</summary>

- Extracting kernel extension code
- Loading and running
- Writing a custom TinyInst module
- Fuzzing and findings
- Conclusion

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Cinema time!](https://2022.hexacon.fr/slides/hexacon2022_AppleAVD.pdf)
- [KextFuzz](https://www.usenix.org/conference/usenixsecurity23/presentation/yin)

**Blog post / write-up**

- [Fairplay research](https://github.com/pwn0rz/fairplay_research)
- [Pishi](https://r00tkitsmm.github.io/fuzzing/2024/11/08/Pishi.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2024/225-2024-11-from-naptime-to-big-sleep.pt-BR.md) · [Próximo post →](../../posts/2024/227-2024-12-windows-tooling-updates-oleviewnet.pt-BR.md)
