# Lifting the (Hyper) Visor: Bypassing Samsung’s Real-Time Kernel Protection

> **Lifting the (Hyper) Visor: bypass do RKP da Samsung**

| Campo | Valor |
|---|---|
| Nº | 062 |
| Data | 2017-02-08 |
| Autor | Gal Beniamini |
| Tamanho | ~5658 palavras (~25 min de leitura) |
| Tags | `Android`, `hypervisor`, `Samsung`, `kernel` |
| Link | https://projectzero.google/2017/02/lifting-hyper-visor-bypassing-samsungs.html |

## Resumo

Gal Beniamini analisa o Real-Time Kernel Protection da Samsung (hypervisor EL2) e mostra como contornar cada mitigação: KASLR, carregar código de kernel arbitrário, proteções de memória EL1 e acesso a memória stage 2.

## Tópicos para estudar

- [ ] ARM exception levels (EL1/EL2) e hipervisores
- [ ] Kernel integrity monitoring
- [ ] Stage 2 translation
- [ ] Bypasses e melhorias de design

<details><summary>Seções do post original</summary>

- HYP 101
- Mitigation #1 - KASLR
- Mitigation #2 - Loading Arbitrary Kernel Code
- Mitigation #3 - Bypassing EL1 Memory Controls
- Mitigation #4 - Accessing Stage 2 Unmapped Memory
- Design Improvements to RKP

</details>

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Us 16 Fogh Using Undocumented CPU Behaviour To See Into Kernel Mode And Break KASLR In The Process](https://www.blackhat.com/docs/us-16/materials/us-16-Fogh-Using-Undocumented-CPU-Behaviour-To-See-Into-Kernel-Mode-And-Break-KASLR-In-The-Process.pdf)
- [Us 16 Jang Breaking Kernel Address Space Layout Randomization KASLR With Intel TSX wp](https://www.blackhat.com/docs/us-16/materials/us-16-Jang-Breaking-Kernel-Address-Space-Layout-Randomization-KASLR-With-Intel-TSX-wp.pdf)

**Blog post / Write-up**

- [RKP documentation](https://www2.samsungknox.com/en/blog/real-time-kernel-protection-rkp)


## Posts do Project Zero citados neste post

- [060 — BitUnmap: Attacking Android Ashmem](../2016/060-2016-12-bitunmap-attacking-android-ashmem.md)

---
[⬅ Voltar ao índice](../../README.md)
