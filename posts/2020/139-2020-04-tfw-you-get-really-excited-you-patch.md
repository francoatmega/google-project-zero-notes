# TFW you-get-really-excited-you-patch-diffed-a-0day-used-in-the-wild-but-then-find-out-it-is-the-wrong-vuln

> **Patch diff de 0-day ITW... do bug errado**

| Campo | Valor |
|---|---|
| Nº | 139 |
| Data | 2020-04-02 |
| Autor | Maddie Stone |
| Tamanho | ~5360 palavras (~23 min de leitura) |
| Tags | `Windows`, `win32k`, `patch diffing`, `ITW` |
| Link | https://projectzero.google/2020/04/tfw-you-get-really-excited-you-patch.html |

## Resumo

Maddie Stone faz patch diff do win32k para CVE-2019-1458 e descobre que achou outra vulnerabilidade; documenta o processo e a causa raiz.

## Tópicos para estudar

- [ ] Patch diffing no Windows 7
- [ ] win32k xxxNextWindow
- [ ] Root cause analysis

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

## Referências externas citadas (artigos, talks, write-ups)

**Talk / Slides / Vídeo**

- [Maddie Stone Whatsup with WhatsApp A Detailed Walk Through of Reverse Engineering CVE 2019 3568](https://thecyberwire.com/stories/Maddie-Stone-Whatsup-with-WhatsApp-A-Detailed-Walk-Through-of-Reverse-Engineering-CVE-2019-3568.html)
- [Slides](https://github.com/maddiestone/ConPresentations/raw/master/Jailbreak2019.WhatsUpWithWhatsApp.pdf)
- [Mandt win32k slides](http://mista.nu/research/mandt-win32k-slides.pdf)
- [Slides](https://j00ru.vexillium.org/slides/2012/zeronights.pdf)
- [Kernel Attacks through User-Mode Callbacks](https://media.blackhat.com/bh-us-11/Mandt/BH_US_11_Mandt_win32k_WP.pdf)

**Blog post / Write-up**

- [Cve 2019 1458 POC](https://github.com/piotrflorczyk/cve-2019-1458_POC)
- [One bit rule system analyzing cve 2016 7255 exploit wild](https://blog.trendmicro.com/trendlabs-security-intelligence/one-bit-rule-system-analyzing-cve-2016-7255-exploit-wild/)
- [Kernel exploitation r0 to r3 transitions via keusermodecallback](https://j00ru.vexillium.org/2010/09/kernel-exploitation-r0-to-r3-transitions-via-keusermodecallback/)


## Posts do Project Zero citados neste post

- [127 — Bad Binder: Android In-The-Wild Exploit](../2019/127-2019-11-bad-binder-android-in-wild-exploit.md)

---
[⬅ Voltar ao índice](../../README.md)
