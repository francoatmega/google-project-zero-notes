# Bypassing VirtualBox Process Hardening on Windows

> **Bypass do hardening de processos do VirtualBox no Windows**

| Campo | Valor |
|---|---|
| Nº | 074 |
| Data | 2017-08-23 |
| Autor | James Forshaw |
| Tamanho | ~5926 palavras (~26 min de leitura) |
| Tags | `Windows`, `VirtualBox`, `DLL loading`, `COM` |
| Link | https://projectzero.google/2017/08/bypassing-virtualbox-process-hardening.html |

## Resumo

Forshaw quebra o "process hardening" do VirtualBox explorando cadeia de confiança no registro COM, carregamento de DLLs em user-mode e carregamento de imagens no kernel.

## Tópicos para estudar

- [ ] Proteção de processo contra admin/usuário
- [ ] COM registration hijacking
- [ ] DLL loading behavior
- [ ] Code integrity e image loading

<details><summary>Seções do post original</summary>

- Oracle VirtualBox Process Hardening
- Exploiting the Chain-of-Trust in COM Registration
- Exploiting User-Mode DLL Loading Behavior
- Exploiting Kernel-Mode Image Loading Behavior
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Larimer VB2011](https://www.virusbulletin.com/uploads/pdf/conference_slides/2011/Larimer-VB2011.pdf)

**Blog post / Write-up**

- [AppLocker bypass](http://subt0x10.blogspot.co.uk/2017/04/bypass-application-whitelisting-script.html)


## Posts do Project Zero citados neste post

- [043 — Between a Rock and a Hard Link](../2015/043-2015-12-between-rock-and-hard-link.md)
- [070 — Exploiting .NET Managed DCOM](070-2017-04-exploiting-net-managed-dcom.md)

---
[⬅ Voltar ao índice](../../README.md)
