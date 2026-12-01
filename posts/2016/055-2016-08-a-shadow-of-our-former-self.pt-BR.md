# 055 · A Shadow of our Former Self

> **A Shadow of our Former Self (shadow object directories)**

🇺🇸 [Read in English](055-2016-08-a-shadow-of-our-former-self.md)

| | |
|---|---|
| **Data** | 2016-08-16 |
| **Autor** | James Forshaw |
| **Tempo de leitura** | ~8 min (1829 palavras) |
| **Tipo** | Pesquisa de vulnerabilidades |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel), [Sandbox](../../TOPICS.pt-BR.md#components-sandbox) |
| **Classes de bug** | [Bug lógico](../../TOPICS.pt-BR.md#bug_classes-logic-bug), [Race condition / TOCTOU](../../TOPICS.pt-BR.md#bug_classes-race-condition) |
| **Técnicas** | [Abuso de symbolic links](../../TOPICS.pt-BR.md#techniques-symlink-abuse), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `object-manager`, `shadow-directories`, `resource-planting` |
| **CVEs** | [CVE-2016-3219](https://www.cve.org/CVERecord?id=CVE-2016-3219) |
| **Post original** | https://projectzero.google/2016/08/a-shadow-of-our-former-self.html |

## Resumo

Após as mitigações de symlinks, Forshaw mostra uma alternativa: shadow object directories no Object Manager, que permitem redirecionar lookups de objetos e continuar explorando bugs de resource planting.

## Checklist de estudo

- [ ] Shadow object directories
- [ ] Contornar mitigações de symbolic links
- [ ] Lookup de nomes no Object Manager

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Posts aprofundados sobre exploração moderna de kernel e navegador no Windows (CFG, CET, HVCI, kCFG, VBS). <sub>leitura · avançado</sub>
- [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas do Forshaw para criar mount points, links do Object Manager e oplocks para reproduzir EoPs lógicos no Windows. <sub>ferramenta · intermediário</sub>

**Ferramentas do Project Zero usadas neste post:**

- [googleprojectzero/symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) — Ferramentas para testar symbolic links, mount points e oplocks no Windows (arquivado).

## Leia antes

- [🟡 029 One font vulnerability to rule them all #1 - BLEND](../../posts/2015/029-2015-07-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability to rule them all #1 - BLEND")
- [🔴 031 One font vulnerability #3 - sandbox escape Windows 8.1 32-bit](../../posts/2015/031-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability #3 - sandbox escape Windows 8.1 32-bit")
- [🔴 034 One font vulnerability #4 - sandbox escape Windows 8.1 64-bit](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md "One font vulnerability #4 - sandbox escape Windows 8.1 64-bit")
- [🟡 035 Mitigações de symbolic links no Windows 10](../../posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.pt-BR.md "Mitigações de symbolic links no Windows 10")
- [🟡 040 Drivers Windows são complicados (TrueCrypt)](../../posts/2015/040-2015-10-windows-drivers-are-truely-tricky.pt-BR.md "Drivers Windows são complicados (TrueCrypt)")

<details><summary>Seções do post original</summary>

- Shadow Object Directories
- Double Trouble
- Behavioural Changes

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [presentation (Vimeo)](https://vimeo.com/album/3416096/video/133002251)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.pt-BR.md) · [Próximo post →](../../posts/2016/056-2016-09-return-to-libstagefright-exploiting.pt-BR.md)
