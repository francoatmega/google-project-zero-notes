# 150 · One Byte to rule them all

> **One Byte to rule them all (iOS)**

🇺🇸 [Read in English](150-2020-07-one-byte-to-rule-them-all.md)

| | |
|---|---|
| **Data** | 2020-07-30 |
| **Autor** | Brandon Azad |
| **Tempo de leitura** | ~38 min (8708 palavras) |
| **Tipo** | Write-up de exploit |
| **Dificuldade** | 🔴 Avançado |
| **Plataformas** | [iOS](../../TOPICS.pt-BR.md#platforms-ios) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Heap overflow](../../TOPICS.pt-BR.md#bug_classes-heap-overflow) |
| **Técnicas** | [Primitiva de leitura/escrita arbitrária](../../TOPICS.pt-BR.md#techniques-arbitrary-rw), [Bypass de PAC](../../TOPICS.pt-BR.md#techniques-pac-bypass), [Bypass de mitigação](../../TOPICS.pt-BR.md#techniques-mitigation-bypass) |
| **Palavras-chave** | `vm-map-copy`, `physical-mapping`, `pan`, `ppl` |
| **CVEs** | [CVE-2020-3837](https://www.cve.org/CVERecord?id=CVE-2020-3837) |
| **Post original** | https://projectzero.google/2020/07/one-byte-to-rule-them-all.html |

## Resumo

Técnica de exploração do kernel iOS que contorna as mitigações recentes: corromper um byte em vm_map_copy para obter mapeamento físico e R/W, discutindo PAN, PPL.

## Checklist de estudo

- [ ] vm_map_copy como estrutura alvo
- [ ] Physical mapping primitive
- [ ] PAN e PPL

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) — Assembly ARM/AArch64 e fundamentos de exploração para iniciantes — pré-requisito para os posts de iOS e Android. <sub>curso · iniciante</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [pwn.college](https://pwn.college/) — Curso gratuito e estruturado, de memory errors até exploração de kernel, com desafios práticos num ambiente no navegador. <sub>curso · iniciante</sub>

## Leia antes

- [🔴 093 Deja-XNU](../../posts/2018/093-2018-10-deja-xnu.pt-BR.md "Deja-XNU")
- [🔴 105 Examinando Pointer Authentication no iPhone XS](../../posts/2019/105-2019-02-examining-pointer-authentication-on.pt-BR.md "Examinando Pointer Authentication no iPhone XS")
- [🔴 109 Splitting atoms in XNU](../../posts/2019/109-2019-04-splitting-atoms-in-xnu.pt-BR.md "Splitting atoms in XNU")
- [🔴 126 KTRW: construindo um iPhone depurável](../../posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.pt-BR.md "KTRW: construindo um iPhone depurável")
- [🟡 142 Panorama de exploits recentes do kernel iOS](../../posts/2020/142-2020-06-a-survey-of-recent-ios-kernel-exploits.pt-BR.md "Panorama de exploits recentes do kernel iOS")

## Leia depois (posts posteriores que citam este)

- [🔴 151 The core of Apple is PPL](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md "The core of Apple is PPL")
- [🟢 163 Oops, I missed it again!](../../posts/2020/163-2020-11-oops-i-missed-it-again.pt-BR.md "Oops, I missed it again!")

<details><summary>Seções do post original</summary>

- I - The Fellowship of the Wiring
- A struct of power
- An old friend
- Leaving the Shire
- A short cut to PAN
- At the sign of the panicking POC
- The road to DRAM's guard
- The voice of PPL
- The palantír
- The back gate is closed
- The taming of sysctl
- III - The Return of the Copyout
- The battle of pmap fields
- The fires of stack doom
- Homeward bound
- The mitigating of the Shire
- "Appendix A": Annals of the exploits
- "Appendix B": Conclusions
- Indices

</details>

## Referências externas citadas

**Paper / PDF**

- [IOS kernel exploitation archaeology](https://census-labs.com/media/iOS-kernel-exploitation-archaeology.pdf)
- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)

**Talk / slides / vídeo**

- [D1T2 Mark Dowd & Tarjei Mandt iOS6 Security](https://conference.hitb.org/hitbsecconf2012kul/materials/D1T2%20-%20Mark%20Dowd%20&%20Tarjei%20Mandt%20-%20iOS6%20Security.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)
- [Attacking the XNU Kernel in El Capitan](https://www.blackhat.com/docs/eu-15/materials/eu-15-Todesco-Attacking-The-XNU-Kernal-In-El-Capitain.pdf)
- [Shooting the OS X El Capitan Kernel Like a Sniper](https://recon.cx/2016/resources/slides/RECON-0xA-Shooting_the_OSX_El_Capitan_Kernel_Like_A_Sniper_Chen_He.pdf)
- [D2 Stefan Esser iOS 10 Kernel Heap Revisited](http://gsec.hitb.org/materials/sg2016/D2%20-%20Stefan%20Esser%20-%20iOS%2010%20Kernel%20Heap%20Revisited.pdf)
- [Us 19 Krstic Behind The Scenes Of IOS And Mas Security](https://i.blackhat.com/USA-19/Thursday/us-19-Krstic-Behind-The-Scenes-Of-IOS-And-Mas-Security.pdf)

**Blog post / write-up**

- [From USR to SVC: Dissecting the 'evasi0n' Kernel Exploit](http://blog.azimuthsecurity.com/2013/02/from-usr-to-svc-dissecting-evasi0n.html)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.pt-BR.md) · [Próximo post →](../../posts/2020/151-2020-07-the-core-of-apple-is-ppl-breaking-xnu.pt-BR.md)
