# Defeating KASLR by Doing Nothing at All

> **Derrotando KASLR sem fazer nada**

| Campo | Valor |
|---|---|
| Nº | 240 |
| Data | 2025-11-03 |
| Autor | Seth Jenkins |
| Tamanho | ~1778 palavras (~8 min de leitura) |
| Tags | `Linux kernel`, `KASLR`, `Android`, `linear map` |
| Link | https://projectzero.google/2025/11/defeating-kaslr-by-doing-nothing-at-all.html |

## Resumo

Em Pixels, o endereço físico do kernel não é randomizado e o linear map é previsível, permitindo calcular endereços virtuais estáticos sem leak.

## Tópicos para estudar

- [ ] Linear mapping do Linux
- [ ] Randomização física vs. virtual
- [ ] Impacto em dispositivos ARM64

<details><summary>Seções do post original</summary>

- Introduction
- The Linux Linear Mapping
- Kernel physical address non-randomization
- Calculating static kernel virtual addresses
- Impact on devices with kernel physical address randomization
- The Prognosis
- Conclusion

</details>

## Posts do Project Zero citados neste post

- [206 — Exploiting CVE-2022-42703 - Bringing back the stack attack](../2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md)

---
[⬅ Voltar ao índice](../../README.md)
