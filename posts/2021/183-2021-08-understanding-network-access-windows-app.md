# Understanding Network Access in Windows AppContainers

> **Acesso à rede em AppContainers Windows**

| Campo | Valor |
|---|---|
| Nº | 183 |
| Data | 2021-08-19 |
| Autor | James Forshaw |
| Tamanho | ~8148 palavras (~35 min de leitura) |
| Tags | `Windows`, `firewall`, `AppContainer`, `sandbox` |
| Link | https://projectzero.google/2021/08/understanding-network-access-windows-app.html |

## Resumo

Arquitetura do Windows Filtering Platform (layers, filters, callout drivers) e como capabilities restringem rede em AppContainers, com bugs encontrados.

## Tópicos para estudar

- [ ] Windows Filtering Platform
- [ ] AppContainer capabilities
- [ ] Inspeção de configuração de firewall

<details><summary>Seções do post original</summary>

- Windows Firewall Architecture Primer
- Layers, Sublayers and Filters
- Filter Conditions
- Inspecting the Firewall Configuration
- Layer Configuration
- Filter Configuration
- Callout Drivers
- AppContainer Network Restrictions
- Client Capabilities
- Server Capabilities
- Localhost Access
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Blog post / Write-up**

- [Find wfp callouts](https://codemachine.com/articles/find_wfp_callouts.html)


---
[⬅ Voltar ao índice](../../README.md)
