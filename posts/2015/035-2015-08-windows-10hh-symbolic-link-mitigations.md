# Windows 10^H^H Symbolic Link Mitigations

> **Mitigações de symbolic links no Windows 10**

| Campo | Valor |
|---|---|
| Nº | 035 |
| Data | 2015-08-25 |
| Autor | James Forshaw |
| Tamanho | ~1643 palavras (~7 min de leitura) |
| Tags | `Windows`, `symbolic links`, `sandbox`, `EoP` |
| Link | https://projectzero.google/2015/08/windows-10hh-symbolic-link-mitigations.html |

## Resumo

Forshaw descreve os tipos de symbolic links do Windows (Object Manager, registry, NTFS mount points), como são usados em ataques de EoP/sandbox escape e as mitigações introduzidas pela Microsoft.

## Tópicos para estudar

- [ ] Object Manager symbolic links
- [ ] Registry key symbolic links
- [ ] NTFS mount points / junctions
- [ ] TOCTOU e resource planting
- [ ] Mitigações para processos sandboxed

<details><summary>Seções do post original</summary>

- Quick Overview of Windows Symbolic Link Support
- Object Manager Symbolic Links
- Registry Key Symbolic Links
- NTFS Mount Points
- Technical Details of Mitigations
- Registry Key Symbolic Link Mitigation (CVE-2015-2429)
- Object Manager Symbolic Link Mitigation (CVE-2015-2428)
- NTFS Mount Point Mitigation (CVE-2015-2430)
- Conclusions

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [presentation (Vimeo)](https://vimeo.com/album/3416096/video/133002251)


---
[⬅ Voltar ao índice](../../README.md)
