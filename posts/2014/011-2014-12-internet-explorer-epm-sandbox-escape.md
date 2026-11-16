# Internet Explorer EPM Sandbox Escape CVE-2014-6350

> **Sandbox escape do IE EPM (CVE-2014-6350)**

| Campo | Valor |
|---|---|
| Nº | 011 |
| Data | 2014-12-01 |
| Autor | James Forshaw |
| Tamanho | ~3737 palavras (~16 min de leitura) |
| Tags | `Windows`, `IE`, `COM`, `sandbox` |
| Link | https://projectzero.google/2014/12/internet-explorer-epm-sandbox-escape.html |

## Resumo

Forshaw explica um sandbox escape do Internet Explorer Enhanced Protected Mode que abusa de COM: marshaling de interfaces, free-threaded marshaler e construção de uma vtable falsa para obter execução de código no broker.

## Tópicos para estudar

- [ ] Modelos de threading do COM, apartments e marshaling
- [ ] Free-Threaded Marshaler (FTM)
- [ ] Arquitetura broker/sandbox do IE
- [ ] Vazamento de segredo por processo e vtable falsa

<details><summary>Seções do post original</summary>

- Posted by James Forshaw
- What Was the Vulnerability?
- Exploiting the Vulnerability
- COM Threading Models, Apartments and Interface Marshaling
- The Free-Threaded Marshaler
- Escaping the Sandbox
- Extract Per-Process Secret
- Constructing a Fake V-Table
- Marshaling an Object into Broker
- Wrapping it Up

</details>

---
[⬅ Voltar ao índice](../../README.md)
