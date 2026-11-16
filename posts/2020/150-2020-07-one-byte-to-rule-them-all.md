# One Byte to rule them all

> **One Byte to rule them all (iOS)**

| Campo | Valor |
|---|---|
| Nº | 150 |
| Data | 2020-07-30 |
| Autor | Brandon Azad |
| Tamanho | ~8708 palavras (~38 min de leitura) |
| Tags | `iOS`, `kernel`, `vm_map_copy`, `PPL` |
| Link | https://projectzero.google/2020/07/one-byte-to-rule-them-all.html |

## Resumo

Técnica de exploração do kernel iOS que contorna as mitigações recentes: corromper um byte em vm_map_copy para obter mapeamento físico e R/W, discutindo PAN, PPL.

## Tópicos para estudar

- [ ] vm_map_copy como estrutura alvo
- [ ] Physical mapping primitive
- [ ] PAN e PPL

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

## Referências externas citadas (artigos, talks, write-ups)

**Paper / PDF**

- [IOS kernel exploitation archaeology](https://census-labs.com/media/iOS-kernel-exploitation-archaeology.pdf)
- [Pointer Authentication Codes](https://www.qualcomm.com/media/documents/files/whitepaper-pointer-authentication-on-armv8-3.pdf)

**Talk / Slides / Vídeo**

- [D1T2 Mark Dowd & Tarjei Mandt iOS6 Security](https://conference.hitb.org/hitbsecconf2012kul/materials/D1T2%20-%20Mark%20Dowd%20&%20Tarjei%20Mandt%20-%20iOS6%20Security.pdf)
- [Tales from iOS 6 Exploitation](https://conference.hitb.org/hitbsecconf2013kul/materials/D2T2%20-%20Stefan%20Esser%20-%20Tales%20from%20iOS%206%20Exploitation%20and%20iOS%207%20Security%20Changes.pdf)
- [Attacking the XNU Kernel in El Capitan](https://www.blackhat.com/docs/eu-15/materials/eu-15-Todesco-Attacking-The-XNU-Kernal-In-El-Capitain.pdf)
- [Shooting the OS X El Capitan Kernel Like a Sniper](https://recon.cx/2016/resources/slides/RECON-0xA-Shooting_the_OSX_El_Capitan_Kernel_Like_A_Sniper_Chen_He.pdf)
- [D2 Stefan Esser iOS 10 Kernel Heap Revisited](http://gsec.hitb.org/materials/sg2016/D2%20-%20Stefan%20Esser%20-%20iOS%2010%20Kernel%20Heap%20Revisited.pdf)
- [Us 19 Krstic Behind The Scenes Of IOS And Mas Security](https://i.blackhat.com/USA-19/Thursday/us-19-Krstic-Behind-The-Scenes-Of-IOS-And-Mas-Security.pdf)

**Blog post / Write-up**

- [From USR to SVC: Dissecting the 'evasi0n' Kernel Exploit](http://blog.azimuthsecurity.com/2013/02/from-usr-to-svc-dissecting-evasi0n.html)


## Posts do Project Zero citados neste post

- [093 — Deja-XNU](../2018/093-2018-10-deja-xnu.md)
- [105 — Examining Pointer Authentication on the iPhone XS](../2019/105-2019-02-examining-pointer-authentication-on.md)
- [109 — Splitting atoms in XNU](../2019/109-2019-04-splitting-atoms-in-xnu.md)
- [126 — KTRW: The journey to build a debuggable iPhone](../2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md)
- [142 — A survey of recent iOS kernel exploits](142-2020-06-a-survey-of-recent-ios-kernel-exploits.md)

---
[⬅ Voltar ao índice](../../README.md)
