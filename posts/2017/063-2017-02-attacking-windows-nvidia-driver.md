# Attacking the Windows NVIDIA Driver

> **Atacando o driver NVIDIA no Windows**

| Campo | Valor |
|---|---|
| Nº | 063 |
| Data | 2017-02-14 |
| Autor | Oliver Chang |
| Tamanho | ~1796 palavras (~8 min de leitura) |
| Tags | `Windows`, `driver`, `GPU`, `kernel` |
| Link | https://projectzero.google/2017/02/attacking-windows-nvidia-driver.html |

## Resumo

Oliver Chang analisa a superfície do driver kernel NVIDIA (WDDM: DxgkDdiEscape etc.) e vários bugs encontrados, discutindo vetores a partir do processo GPU do Chrome.

## Tópicos para estudar

- [ ] Interfaces WDDM (Escape, SubmitBuffer)
- [ ] Validação incorreta de entradas de usuário
- [ ] Superfície de drivers de GPU

<details><summary>Seções do post original</summary>

- Kernel WDDM interfaces
- DxgkDdiEscape
- DxgkDdiSubmitBufferVirtual
- Others
- Exposed devices
- More interesting bugs
- NvStreamKms
- Incorrect validation in UVMLiteController
- Remote attack vector?
- NVIDIA’s response
- Timeline
- Patch gap
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [372.90 win10 win8 win7 desktop release notes](http://us.download.nvidia.com/Windows/372.90/372.90-win10-win8-win7-desktop-release-notes.pdf)


---
[⬅ Voltar ao índice](../../README.md)
