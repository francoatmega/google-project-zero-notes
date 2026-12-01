# 242 · Thinking Outside The Box [dusted off draft from 2017]

> **Thinking Outside The Box (rascunho de 2017)**

🇺🇸 [Read in English](242-2025-12-thinking-outside-the-box.md)

| | |
|---|---|
| **Data** | 2025-12-16 |
| **Autor** | Jann Horn |
| **Tempo de leitura** | ~10 min (2341 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Hipervisor / VM](../../TOPICS.pt-BR.md#components-hypervisor), [Stack de rede e protocolos](../../TOPICS.pt-BR.md#components-network) |
| **Classes de bug** | [Acesso fora dos limites (OOB)](../../TOPICS.pt-BR.md#bug_classes-out-of-bounds) |
| **Técnicas** | [Escape de VM](../../TOPICS.pt-BR.md#techniques-vm-escape) |
| **Palavras-chave** | `virtualbox`, `packet-heap`, `dusted-off-draft` |
| **CVEs** | [CVE-2017-3558](https://www.cve.org/CVERecord?id=CVE-2017-3558) |
| **Post original** | https://projectzero.google/2025/12/thinking-outside-the-box.html |

## Resumo

Rascunho antigo de Jann Horn: escape de VM no VirtualBox (CVE-2017-3558) via heap de pacotes de rede até o processo host.

## Checklist de estudo

- [ ] Heap de pacotes do VirtualBox
- [ ] VM → userspace do host

## Leia depois (posts posteriores que citam este)

- [🟢 243 Bem-vindo ao novo blog do Project Zero](../../posts/2025/243-2025-12-welcome.pt-BR.md "Bem-vindo ao novo blog do Project Zero")

<details><summary>Seções do post original</summary>

- Preface
- Introduction
- The packet heap in VirtualBox
- The Vulnerability
- Exploitation: Going up to host userspace
- Conclusion [from the future]

</details>

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2025/241-2025-12-android-itw-dng.pt-BR.md) · [Próximo post →](../../posts/2025/243-2025-12-welcome.pt-BR.md)
