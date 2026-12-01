# 214 · Summary: MTE As Implemented

> **Resumo: MTE na prática**

🇺🇸 [Read in English](214-2023-08-summary-mte-as-implemented.md)

| | |
|---|---|
| **Data** | 2023-08-02 |
| **Autor** | Mark Brand |
| **Tempo de leitura** | ~2 min (417 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟢 Iniciante |
| **Plataformas** | [Android](../../TOPICS.pt-BR.md#platforms-android) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Serviços e daemons do SO](../../TOPICS.pt-BR.md#components-os-services) |
| **Técnicas** | [Memory tagging (MTE)](../../TOPICS.pt-BR.md#techniques-mte) |
| **Palavras-chave** | `arm`, `conclusions`, `mte-as-implemented` |
| **Série** | [MTE As Implemented](../../README.pt-BR.md#series-mte-as-implemented) — parte 4 de 5 · ← [parte anterior](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md) · [próxima parte](../../posts/2023/217-2023-11-first-handset-with-mte-on-market.pt-BR.md) → |
| **Post original** | https://projectzero.google/2023/08/summary-mte-as-implemented.html |

## Resumo

Conclusões da série: apesar das limitações, MTE é o caminho mais promissor para melhorar a segurança de C/C++ em 2023, especialmente em modo SYNC.

## Checklist de estudo

- [ ] Efetividade geral do MTE
- [ ] Recomendações de configuração

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) — Workshop prático que reconstrói o exploit do Bad Binder (CVE-2019-2215) num emulador, passo a passo. <sub>lab · intermediário</sub>
- [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) — Advisories públicos e exploits completos do Google, incluindo todas as submissões de kernelCTF e v8CTF. <sub>leitura · avançado</sub>

## Leia antes

- [🔴 211 MTE na prática, parte 1: testes de implementação](../../posts/2023/211-2023-08-mte-as-implemented-part-1.pt-BR.md "MTE na prática, parte 1: testes de implementação")
- [🔴 212 MTE na prática, parte 2: estudos de caso de mitigação](../../posts/2023/212-2023-08-mte-as-implemented-part-2-mitigation.pt-BR.md "MTE na prática, parte 2: estudos de caso de mitigação")
- [🔴 213 MTE na prática, parte 3: o kernel](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md "MTE na prática, parte 3: o kernel")

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2023/213-2023-08-mte-as-implemented-part-3-kernel.pt-BR.md) · [Próximo post →](../../posts/2023/215-2023-09-analyzing-modern-in-wild-android-exploit.pt-BR.md)
