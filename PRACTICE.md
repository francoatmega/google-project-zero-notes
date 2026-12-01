# Practice & tools

🇧🇷 [Leia em português](PRACTICE.pt-BR.md)

[Home](README.md) · [Learning tracks](TRACKS.md) · [Topic index](TOPICS.md) · **Practice & tools** · [References](REFERENCES.md) · [Glossary](GLOSSARY.md)

A hand-curated catalog of CTFs, labs, courses, readings and tools. Each post page recommends the entries that match its bug class, technique and platform. Only links that were checked by hand are listed here — the matching is automatic, the catalog is not.

## CTFs & wargames

| Resource | Level | Description | Recommended in |
|---|---|---|:-:|
| [ROP Emporium](https://ropemporium.com/) | 🟢 Beginner | A graded series of challenges that teach return-oriented programming one concept at a time. | 2 posts |
| [CTFtime](https://ctftime.org/) | 🟢 Beginner | Calendar of upcoming CTFs and archive of write-ups — search for the bug class you are studying. | 0 posts |
| [pwnable.kr](http://pwnable.kr/) | 🟡 Intermediate | Always-on wargame with pwn challenges from toddler's bottle to hacker's secret. | 2 posts |
| [pwnable.tw](https://pwnable.tw/) | 🔴 Advanced | Harder always-on wargame focused on heap exploitation and modern glibc. | 3 posts |
| [Google kernelCTF](https://google.github.io/security-research/kernelctf/rules.html) | 🔴 Advanced | Google's live Linux kernel exploitation program; the submitted exploits in google/security-research are excellent study material. | 9 posts |
| [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) | 🔴 Advanced | Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. | 10 posts |

## Labs & exercises

| Resource | Level | Description | Recommended in |
|---|---|---|:-:|
| [Exploit Education (Phoenix, Nebula, Fusion)](https://exploit.education/) | 🟢 Beginner | Pre-built VMs with stack, heap, format-string and logic-bug levels on Linux. | 2 posts |
| [Fuzzing101 (Antonio Morales)](https://github.com/antonio-morales/Fuzzing101) | 🟢 Beginner | Ten exercises that reproduce real CVEs with AFL++ (libraries, parsers, the kernel), each with a solution. | 19 posts |
| [libFuzzer tutorial (google/fuzzing)](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md) | 🟢 Beginner | Short hands-on tutorial for writing in-process fuzz targets with libFuzzer and sanitizers. | 16 posts |
| [how2heap (shellphish)](https://github.com/shellphish/how2heap) | 🟡 Intermediate | Small, runnable programs demonstrating every classic glibc heap exploitation technique. | 3 posts |
| [Android Kernel Exploitation workshop (cloudfuzz)](https://github.com/cloudfuzz/android-kernel-exploitation) | 🟡 Intermediate | Hands-on workshop that rebuilds the Bad Binder exploit (CVE-2019-2215) on an emulator, step by step. | 17 posts |
| [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) | 🟡 Intermediate | Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. | 29 posts |
| [SafeSide (Google)](https://github.com/google/safeside) | 🟡 Intermediate | Small, runnable demonstrations of Spectre-style speculative execution leaks. | 4 posts |
| [rowhammer-test (Google)](https://github.com/google/rowhammer-test) | 🟡 Intermediate | The original program used to test machines for rowhammer bit flips. | 1 posts |

## Courses

| Resource | Level | Description | Recommended in |
|---|---|---|:-:|
| [pwn.college](https://pwn.college/) | 🟢 Beginner | Free, structured course from memory errors to kernel exploitation, with hands-on challenges in a browser workspace. | 97 posts |
| [RPISEC Modern Binary Exploitation](https://github.com/RPISEC/MBE) | 🟢 Beginner | University course (slides + labs) covering memory corruption, ROP, heap and kernel basics. | 25 posts |
| [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) | 🟢 Beginner | An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. | 79 posts |
| [Azeria Labs: ARM assembly & exploitation](https://azeria-labs.com/writing-arm-assembly-part-1/) | 🟢 Beginner | Beginner-friendly ARM/AArch64 assembly and exploitation basics — a prerequisite for iOS and Android posts. | 9 posts |
| [PAWNYABLE: Linux kernel exploitation](https://pawnyable.cafe/linux-kernel/) | 🟡 Intermediate | Step-by-step Linux kernel exploitation course with QEMU images: stack/heap overflows, UAF, races, SMEP/SMAP/KPTI bypass. | 27 posts |
| [The Fuzzing Book](https://www.fuzzingbook.org/) | 🟡 Intermediate | Interactive book on grammar-based, coverage-guided and search-based fuzzing — the theory behind Domato and Fuzzilli. | 10 posts |

## Readings

| Resource | Level | Description | Recommended in |
|---|---|---|:-:|
| [FuzzySecurity Windows exploit development tutorials](https://www.fuzzysecurity.com/tutorials.html) | 🟢 Beginner | Classic Windows exploit development tutorials: SEH, egghunters, heap spraying and HEVD kernel exploitation. | 24 posts |
| [Learning Linux kernel exploitation (lkmidas)](https://lkmidas.github.io/posts/20210123-linux-kernel-pwn-part-1/) | 🟡 Intermediate | Classic blog series solving a kernel CTF challenge while adding one mitigation at a time (SMEP, SMAP, KPTI, KASLR). | 3 posts |
| [xairy/linux-kernel-exploitation](https://github.com/xairy/linux-kernel-exploitation) | 🟡 Intermediate | Curated, constantly updated index of Linux kernel exploitation write-ups, techniques and CTF tasks. | 0 posts |
| [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) | 🟡 Intermediate | Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. | 15 posts |
| [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) | 🟡 Intermediate | saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. | 12 posts |
| [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) | 🟡 Intermediate | Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. | 14 posts |
| [awesome-browser-exploit](https://github.com/Escapingbug/awesome-browser-exploit) | 🟡 Intermediate | Curated list of browser exploitation write-ups, CTF challenges and tools for V8, JSC and SpiderMonkey. | 18 posts |
| [*OS Internals (Jonathan Levin)](https://newosxbook.com/) | 🟡 Intermediate | The reference books and tools (jtool) on macOS/iOS internals and security. | 25 posts |
| [macOS-iOS-system-security (curated list)](https://github.com/houjingyi233/macOS-iOS-system-security) | 🟡 Intermediate | Curated list of macOS/iOS vulnerability write-ups, talks and exploits grouped by component. | 0 posts |
| [0days In-the-Wild root cause analyses (Project Zero)](https://googleprojectzero.github.io/0days-in-the-wild/) | 🟡 Intermediate | Project Zero's tracker and RCAs of every detected ITW 0-day — perfect for practising root cause and variant analysis. | 23 posts |
| [google/security-research (PoCs & kernelCTF exploits)](https://github.com/google/security-research) | 🔴 Advanced | Google's public advisories and full exploits, including every kernelCTF and v8CTF submission. | 13 posts |
| [Connor McGarr's blog](https://connormcgarr.github.io/) | 🔴 Advanced | Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). | 18 posts |
| [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) | 🔴 Advanced | Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. | 18 posts |
| [Meltdown and Spectre (papers & site)](https://meltdownattack.com/) | 🔴 Advanced | The original Meltdown and Spectre papers, FAQ and links to PoCs. | 4 posts |

## Tools

| Resource | Level | Description | Recommended in |
|---|---|---|:-:|
| [like-dbg](https://github.com/0xricksanchez/like-dbg) | 🟡 Intermediate | Dockerised framework to build any Linux kernel version and debug it in QEMU with GDB — ideal for reproducing kernel bugs. | 1 posts |
| [symboliclink-testing-tools (Project Zero)](https://github.com/googleprojectzero/symboliclink-testing-tools) | 🟡 Intermediate | Forshaw's tools to create mount points, object manager links and oplocks to reproduce Windows logical EoP bugs. | 10 posts |
| [sandbox-attacksurface-analysis-tools / NtObjectManager (Project Zero)](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) | 🟡 Intermediate | PowerShell module and tools to inspect tokens, objects, RPC/COM servers and what a sandboxed process can reach. | 41 posts |
| [OleView.NET](https://github.com/tyranid/oleviewdotnet) | 🟡 Intermediate | Forshaw's tool to enumerate and call COM classes, interfaces and proxies — the starting point for COM research. | 10 posts |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | 🟡 Intermediate | The standard coverage-guided fuzzer; supports QEMU, Frida and Unicorn modes for closed-source targets. | 7 posts |
| [OSS-Fuzz](https://google.github.io/oss-fuzz/) | 🟡 Intermediate | Continuous fuzzing for open-source projects; reading its fuzz targets is a great way to learn harness design. | 15 posts |
| [Nexmon (Broadcom Wi-Fi firmware patching)](https://github.com/seemoo-lab/nexmon) | 🔴 Advanced | C-based firmware patching framework for Broadcom Wi-Fi chips — hands-on with the firmware attacked in Over The Air. | 10 posts |
| [syzkaller](https://github.com/google/syzkaller) | 🔴 Advanced | Google's coverage-guided kernel fuzzer; its dashboard (syzbot) is a free source of real kernel bugs to analyse. | 1 posts |

## Project Zero tools

From [github.com/googleprojectzero](https://github.com/googleprojectzero). Archived repositories still work as references.

| Repository | What it is | Related posts |
|---|---|---|
| [fuzzilli](https://github.com/googleprojectzero/fuzzilli) | Coverage-guided JavaScript engine fuzzer based on an intermediate language (FuzzIL). | [🔴 112](posts/2019/112-2019-05-trashing-flow-of-data.md "Trashing the Flow of Data"), [🟢 161](posts/2020/161-2020-10-announcing-fuzzilli-research-grant.md "Announcing the Fuzzilli Research Grant Program"), [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.md "Fuzzing Closed-Source JavaScript Engines with Coverage Feedback"), [🟢 257](posts/2026/257-2026-10-fuzzing-v-AI.md "Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines") |
| [domato](https://github.com/googleprojectzero/domato) | Grammar-based DOM fuzzer, also used for VBScript and other languages. | [🟡 075](posts/2017/075-2017-09-the-great-dom-fuzz-off-of-2017.md "The Great DOM Fuzz-off of 2017"), [🔴 091](posts/2018/091-2018-10-365-days-later-finding-and-exploiting.md "365 Days Later: Finding and Exploiting Safari Bugs using Publicly Available Tools"), [🟡 102](posts/2018/102-2018-12-on-vbscript.md "On VBScript") |
| [Jackalope](https://github.com/googleprojectzero/Jackalope) | Binary, coverage-guided fuzzer for Windows, macOS, Linux and Android (closed-source targets). | [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.md "Fuzzing Closed-Source JavaScript Engines with Coverage Feedback"), [🟡 234](posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md "Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages"), [🟡 252](posts/2026/252-2026-03-mutational-grammar-fuzzing.md "On the Effectiveness of Mutational Grammar Fuzzing") |
| [TinyInst](https://github.com/googleprojectzero/TinyInst) | Lightweight dynamic instrumentation library used to collect coverage from closed-source code. | [🟡 184](posts/2021/184-2021-09-fuzzing-closed-source-javascript.md "Fuzzing Closed-Source JavaScript Engines with Coverage Feedback"), [🟡 226](posts/2024/226-2024-11-simple-macos-kernel-extension-fuzzing.md "Simple macOS kernel extension fuzzing in userspace with IDA and TinyInst"), [🟡 234](posts/2025/234-2025-05-breaking-sound-barrier-part-i-fuzzing.md "Breaking the Sound Barrier Part I: Fuzzing CoreAudio with Mach Messages") |
| [winafl](https://github.com/googleprojectzero/winafl) | Fork of AFL for fuzzing Windows binaries. | — |
| [sandbox-attacksurface-analysis-tools](https://github.com/googleprojectzero/sandbox-attacksurface-analysis-tools) | NtObjectManager and tools to analyse Windows sandboxes, tokens, RPC and COM. | [🟢 042](posts/2015/042-2015-11-windows-sandbox-attack-surface-analysis.md "Windows Sandbox Attack Surface Analysis"), [🟡 111](posts/2019/111-2019-04-windows-exploitation-tricks-abusing.md "Windows Exploitation Tricks: Abusing the User-Mode Debugger"), [🟡 129](posts/2019/129-2019-12-calling-local-windows-rpc-servers-from.md "Calling Local Windows RPC Servers from .NET"), [🟡 183](posts/2021/183-2021-08-understanding-network-access-windows-app.md "Understanding Network Access in Windows AppContainers") |
| [0days-in-the-wild](https://github.com/googleprojectzero/0days-in-the-wild) | Data and root cause analyses of 0-days exploited in the wild. | [🟢 148](posts/2020/148-2020-07-detection-deficit-year-in-review-of-0.md "Detection Deficit: A Year in Review of 0-days Used In-The-Wild in 2019"), [🟢 149](posts/2020/149-2020-07-root-cause-analyses-for-0-day-in-wild.md "Root Cause Analyses for 0-day In-the-Wild Exploits"), [🟡 176](posts/2021/176-2021-02-deja-vu-lnerability.md "Déjà vu-lnerability"), [🟢 196](posts/2022/196-2022-04-the-more-you-know-more-you-know-you.md "The More You Know, The More You Know You Don’t Know"), [🟢 200](posts/2022/200-2022-06-2022-0-day-in-wild-exploitationso-far.md "2022 0-day In-the-Wild Exploitation…so far") |
| [p0tools](https://github.com/googleprojectzero/p0tools) | Assorted Project Zero docs and tools that accompany blog posts. | — |
| [MAccConc](https://github.com/googleprojectzero/MAccConc) | Memory access tracing and delay injection to test race conditions. | [🟡 254](posts/2026/254-2026-09-maccconc-race-condition.md "Testing race conditions with memory access tracing and stack-based delay injection") |
| [symboliclink-testing-tools](https://github.com/googleprojectzero/symboliclink-testing-tools) | Tools to test Windows symbolic link, mount point and oplock tricks (archived). | [🟡 035](posts/2015/035-2015-08-windows-10hh-symbolic-link-mitigations.md "Windows 10^H^H Symbolic Link Mitigations"), [🟡 043](posts/2015/043-2015-12-between-rock-and-hard-link.md "Between a Rock and a Hard Link"), [🟡 055](posts/2016/055-2016-08-a-shadow-of-our-former-self.md "A Shadow of our Former Self"), [🟡 073](posts/2017/073-2017-08-windows-exploitation-tricks-arbitrary.md "Windows Exploitation Tricks: Arbitrary Directory Creation to Arbitrary File Read"), [🟡 087](posts/2018/087-2018-08-windows-exploitation-tricks-exploiting.md "Windows Exploitation Tricks: Exploiting Arbitrary Object Directory Creation for Local Elevation of Privilege") |
| [bochspwn-reloaded](https://github.com/googleprojectzero/bochspwn-reloaded) | Bochs instrumentation that detects kernel memory disclosure (archived). | [🟡 084](posts/2018/084-2018-06-detecting-kernel-memory-disclosure.md "Detecting Kernel Memory Disclosure – Whitepaper") |
| [BrokenType](https://github.com/googleprojectzero/BrokenType) | TrueType/OpenType font fuzzing toolset (archived). | [🟢 052](posts/2016/052-2016-06-a-year-of-windows-kernel-font-fuzzing-1.md "A year of Windows kernel font fuzzing #1: the results"), [🟡 054](posts/2016/054-2016-07-a-year-of-windows-kernel-font-fuzzing-2.md "A year of Windows kernel font fuzzing #2: the techniques") |
| [functionsimsearch](https://github.com/googleprojectzero/functionsimsearch) | SimHash-based binary function similarity search (archived). | [🟡 101](posts/2018/101-2018-12-searching-statically-linked-vulnerable.md "Searching statically-linked vulnerable library functions in executable code") |
| [ktrw](https://github.com/googleprojectzero/ktrw) | iOS kernel debugger for production iPhones (archived). | [🔴 126](posts/2019/126-2019-10-ktrw-journey-to-build-debuggable-iphone.md "KTRW: The journey to build a debuggable iPhone") |
| [SkCodecFuzzer](https://github.com/googleprojectzero/SkCodecFuzzer) | Harness for fuzzing Skia image codecs on Android, used for Qmage (archived). | [🟡 146](posts/2020/146-2020-07-mms-exploit-part-2-effective-fuzzing-qmage.md "MMS Exploit Part 2: Effective Fuzzing of the Qmage Codec") |
| [SockFuzzer](https://github.com/googleprojectzero/SockFuzzer) | XNU network stack fuzzer running in userspace (archived). | [🟡 128](posts/2019/128-2019-12-sockpuppet-walkthrough-of-kernel.md "SockPuppet: A Walkthrough of a Kernel Exploit for iOS 12.4"), [🟡 180](posts/2021/180-2021-04-designing-sockfuzzer-network-syscall.md "Designing sockfuzzer, a network syscall fuzzer for XNU") |
| [iOS-messaging-tools](https://github.com/googleprojectzero/iOS-messaging-tools) | Tools for researching the iMessage attack surface (archived). | [🟡 113](posts/2019/113-2019-08-the-fully-remote-attack-surface-of.md "The Fully Remote Attack Surface of the iPhone"), [🔴 131](posts/2020/131-2020-01-remote-iphone-exploitation-part-1.md "Remote iPhone Exploitation Part 1: Poking Memory via iMessage and CVE-2019-8641") |
