# 033 · Three bypasses and a fix for one of Flash's Vector.<*> mitigations

> **Três bypasses e um fix para mitigação de Vector.<*> do Flash**

🇺🇸 [Read in English](033-2015-08-three-bypasses-and-fix-for-one-of.md)

| | |
|---|---|
| **Data** | 2015-08-19 |
| **Autor** | Chris Evans |
| **Tempo de leitura** | ~7 min (1701 palavras) |
| **Tipo** | Análise de mitigação |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Multiplataforma](../../TOPICS.pt-BR.md#platforms-multi) |
| **Componentes** | [Plugins (Flash, Reader)](../../TOPICS.pt-BR.md#components-plugin) |
| **Técnicas** | [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `flash`, `vector-length`, `cookie` |
| **Post original** | https://projectzero.google/2015/08/three-bypasses-and-fix-for-one-of.html |

## Resumo

Mostra três formas de contornar a primeira implementação da checagem de length de Vector do Flash, e como foi corrigida — ilustrando a iteração natural de mitigações novas.

## Checklist de estudo

- [ ] Avaliação crítica de mitigações
- [ ] Bypass de cookies/checksums
- [ ] Iteração e endurecimento de mitigações

## Leia antes

- [🟡 027 Mitigações de exploit no Flash 18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.pt-BR.md "Mitigações de exploit no Flash 18.0.0.209")

## Referências externas citadas

**Talk / slides / vídeo**

- [Pwnium 2 use-after-free exploit](http://conference.hitb.org/hitbsecconf2012kul/materials/D2T1%20-%20Chris%20Evans%20-%20Element%201337%20in%20the%20Periodic%20Table%20-%20Pwnium.pdf)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2015/032-2015-08-attacking-ecmascript-engines-with.pt-BR.md) · [Próximo post →](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.pt-BR.md)
