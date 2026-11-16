# Examining Pointer Authentication on the iPhone XS

> **Examinando Pointer Authentication no iPhone XS**

| Campo | Valor |
|---|---|
| Nº | 105 |
| Data | 2019-02-01 |
| Autor | Brandon Azad |
| Tamanho | ~9905 palavras (~43 min de leitura) |
| Tags | `iOS`, `PAC`, `ARMv8.3`, `kernel` |
| Link | https://projectzero.google/2019/02/examining-pointer-authentication-on.html |

## Resumo

Análise da implementação de PAC da Apple no A12 e técnica para, com R/W de kernel, forjar assinaturas PAC das chaves A e executar código via JOP.

## Tópicos para estudar

- [ ] ARMv8.3 Pointer Authentication
- [ ] Signing gadgets e fraquezas
- [ ] Onde as chaves PAC são configuradas
- [ ] Forjar PACs a partir de R/W de kernel

<details><summary>Seções do post original</summary>

- ARMv8.3-A Pointer Authentication
- A known limitation: signing gadgets
- Weaknesses against kernel attackers
- Reading PAC keys from kernel memory
- Cross-EL PAC forgeries
- Cross-key PAC forgeries
- Finding an entry point for kernel code execution
- Analyzing PAC on the A12
- Finding where PAC keys are set
- Observing runtime behavior
- Bypass attempts
- Implementation theories
- PAC EL-impersonation
- PAC-enable bits in SCTLR_EL1
- The (non-)existence of signing gadgets
- The fourth weakness
- A complete A-key forgery strategy for 16C50
- Stage 1: PACIZA-forgery
- Stage 2: PACIA/PACDA forgery
- Timeline
- Apple's fix
- Brute-force strategies
- Conclusion

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)
- [ARM A64 Instruction Set Architecture](https://static.docs.arm.com/ddi0596/a/DDI_0596_ARM_a64_instruction_set_architecture.pdf)

**Talk / Slides / Vídeo**

- [Mark Rutland's slides](https://events.static.linuxfound.org/sites/events/files/slides/slides_23.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)


---
[⬅ Voltar ao índice](../../README.md)
