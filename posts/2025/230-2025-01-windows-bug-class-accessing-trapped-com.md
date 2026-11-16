# Windows Bug Class: Accessing Trapped COM Objects with IDispatch

> **Classe de bug: objetos COM presos via IDispatch**

| Campo | Valor |
|---|---|
| Nº | 230 |
| Data | 2025-01-30 |
| Autor | James Forshaw |
| Tamanho | ~4232 palavras (~18 min de leitura) |
| Tags | `Windows`, `COM`, `IDispatch`, `PPL` |
| Link | https://projectzero.google/2025/01/windows-bug-class-accessing-trapped-com.html |

## Resumo

Objetos COM acessíveis via IDispatch/type libraries podem expor objetos "presos" do lado do servidor, permitindo injeção em processos protegidos.

## Tópicos para estudar

- [ ] IDispatch e type info
- [ ] Remoting e boundaries
- [ ] Protected Process injection

<details><summary>Seções do post original</summary>

- Where Does IDispatch Fits In?
- Protected Process Injection
- The Problem with Windows 11
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Others](https://blog.slowerzs.net/posts/pplsystem/)


## Posts do Project Zero citados neste post

- [070 — Exploiting .NET Managed DCOM](../2017/070-2017-04-exploiting-net-managed-dcom.md)
- [092 — Injecting Code into Windows Protected Processes using COM - Part 1](../2018/092-2018-10-injecting-code-into-windows-protected.md)

---
[⬅ Voltar ao índice](../../README.md)
