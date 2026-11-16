# In-Console-Able

> **In-Console-Able - escapando de job objects no Windows**

| Campo | Valor |
|---|---|
| Nº | 020 |
| Data | 2015-05-04 |
| Autor | James Forshaw |
| Tamanho | ~2689 palavras (~12 min de leitura) |
| Tags | `Windows`, `sandbox`, `job objects`, `Chrome` |
| Link | https://projectzero.google/2015/05/in-console-able.html |

## Resumo

Bug não corrigido no Windows 8.1 no driver de console que permite escapar de job objects restritivos, útil para cadeias de sandbox escape no Chrome; inclui como testar o exploit dentro de um renderer.

## Tópicos para estudar

- [ ] Job objects e restrições de criação de processos
- [ ] Driver de console (conhost) e sua superfície
- [ ] Testar código dentro do renderer do Chrome
- [ ] Fragilidade de sandboxes user-mode no Windows

<details><summary>Seções do post original</summary>

- Windows Job Objects
- Console Driver Vulnerability
- Exploiting the Issue in a Chrome Renderer
- Custom Test Code in a Renderer
- Testing the Exploit
- Capturing New Process
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Windows Sandbox Paradox (SC2015).mp4](https://ia601501.us.archive.org/15/items/shmoocon-2015-videos-playlist/Windows%20Sandbox%20Paradox%20%5BSC2015%5D.mp4)
- [The windows sandbox paradox](http://nullcon.net/website/archives/ppt/goa-15/the-windows-sandbox-paradox.pdf)


---
[⬅ Voltar ao índice](../../README.md)
