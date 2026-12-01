# 139 · TFW you-get-really-excited-you-patch-diffed-a-0day-used-in-the-wild-but-then-find-out-it-is-the-wrong-vuln

> **Patch diff de 0-day ITW... do bug errado**

🇺🇸 [Read in English](139-2020-04-tfw-you-get-really-excited-you-patch.md)

| | |
|---|---|
| **Data** | 2020-04-02 |
| **Autor** | Maddie Stone |
| **Tempo de leitura** | ~23 min (5360 palavras) |
| **Tipo** | Análise de exploit in-the-wild |
| **Dificuldade** | 🟡 Intermediário |
| **Plataformas** | [Windows](../../TOPICS.pt-BR.md#platforms-windows) |
| **Componentes** | [Kernel](../../TOPICS.pt-BR.md#components-kernel) |
| **Classes de bug** | [Use-after-free](../../TOPICS.pt-BR.md#bug_classes-use-after-free) |
| **Técnicas** | [Patch diffing / análise de patch](../../TOPICS.pt-BR.md#techniques-patch-analysis), [Engenharia reversa](../../TOPICS.pt-BR.md#techniques-reverse-engineering) |
| **Palavras-chave** | `win32k`, `windows-7`, `xxxnextwindow`, `root-cause-analysis` |
| **CVEs** | [CVE-2016-7255](https://www.cve.org/CVERecord?id=CVE-2016-7255), [CVE-2019-1362](https://www.cve.org/CVERecord?id=CVE-2019-1362), [CVE-2019-13720](https://www.cve.org/CVERecord?id=CVE-2019-13720), [CVE-2019-1433](https://www.cve.org/CVERecord?id=CVE-2019-1433), [CVE-2019-1458](https://www.cve.org/CVERecord?id=CVE-2019-1458), [CVE-2019-1468](https://www.cve.org/CVERecord?id=CVE-2019-1468) |
| **Post original** | https://projectzero.google/2020/04/tfw-you-get-really-excited-you-patch.html |

## Resumo

Maddie Stone faz patch diff do win32k para CVE-2019-1458 e descobre que achou outra vulnerabilidade; documenta o processo e a causa raiz.

## Checklist de estudo

- [ ] Patch diffing no Windows 7
- [ ] win32k xxxNextWindow
- [ ] Root cause analysis

## Prática

Recursos escolhidos do [catálogo de prática](../../PRACTICE.pt-BR.md) pela classe de bug, técnica e plataforma.

- [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) — Planilha e RCAs do Project Zero de todo 0-day ITW detectado — perfeito para treinar root cause e variant analysis. <sub>leitura · intermediário</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — Introdução a exploração binária/reversing baseada em desafios de CTF resolvidos, organizada por técnica. <sub>curso · iniciante</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Driver Windows intencionalmente vulnerável com stack/pool overflow, UAF, type confusion, double fetch e mais. <sub>lab · intermediário</sub>

## Leia antes

- [🔴 127 Bad Binder: exploit Android ITW](../../posts/2019/127-2019-11-bad-binder-android-in-wild-exploit.pt-BR.md "Bad Binder: exploit Android ITW")

<details><summary>Seções do post original</summary>

- INTRODUCTION
- MY PROCESS
- PATCH DIFFING WINDOWS 7 WIN32K.SYS
- EXPLORING THE WRONG CHANGES
- NARROWING IT DOWN TO xxxNextWindow and xxxKeyEvent
- REVERSING THE VULNERABILITY
- RESOURCES
- TIMELINE
- CVE-2019-1458 CVE-2019-1433 ROOT CAUSE ANALYSIS
- OVERVIEW
- DETAILED WALK THROUGH
- ANALYZED SAMPLES
- OVERVIEW
- TRIGGERING xxxNextWindow
- FREEING THE QUEUE in xxxNextWindow
- USER-MODE CALLBACK in xxxMoveSwitchWndHilite
- USING THE FREED QUEUE
- WINDOWS 10
- FIXING THE VULNERABILITY
- zzzDestroyQueue Patch
- xxxKeyEvent (Windows 7)/EditionHandleAndPostKeyEvent (Windows 10) Patch
- CONCLUSION

</details>

## Referências externas citadas

**Talk / slides / vídeo**

- [Maddie Stone Whatsup with WhatsApp A Detailed Walk Through of Reverse Engineering CVE 2019 3568](https://thecyberwire.com/stories/Maddie-Stone-Whatsup-with-WhatsApp-A-Detailed-Walk-Through-of-Reverse-Engineering-CVE-2019-3568.html)
- [Slides](https://github.com/maddiestone/ConPresentations/raw/master/Jailbreak2019.WhatsUpWithWhatsApp.pdf)
- [Mandt win32k slides](http://mista.nu/research/mandt-win32k-slides.pdf)
- [Slides](https://j00ru.vexillium.org/slides/2012/zeronights.pdf)
- [Kernel Attacks through User-Mode Callbacks](https://media.blackhat.com/bh-us-11/Mandt/BH_US_11_Mandt_win32k_WP.pdf)

**Blog post / write-up**

- [Cve 2019 1458 POC](https://github.com/piotrflorczyk/cve-2019-1458_POC)
- [One bit rule system analyzing cve 2016 7255 exploit wild](https://blog.trendmicro.com/trendlabs-security-intelligence/one-bit-rule-system-analyzing-cve-2016-7255-exploit-wild/)
- [Kernel exploitation r0 to r3 transitions via keusermodecallback](https://j00ru.vexillium.org/2010/09/kernel-exploitation-r0-to-r3-transitions-via-keusermodecallback/)

---
[⬅ Voltar ao índice](../../README.pt-BR.md) · [← Post anterior](../../posts/2020/138-2020-02-escaping-chrome-sandbox-with-ridl.pt-BR.md) · [Próximo post →](../../posts/2020/140-2020-04-you-wont-believe-what-this-one-line.pt-BR.md)
