# Glossary

🇧🇷 [Leia em português](GLOSSARY.pt-BR.md)

[Home](README.md) · [Learning tracks](TRACKS.md) · [Topic index](TOPICS.md) · [Practice & tools](PRACTICE.md) · [References](REFERENCES.md) · **Glossary**

| Term | Meaning |
|---|---|
| **0-day / n-day** | A vulnerability unknown to (or unpatched by) the vendor when exploited; an n-day is already patched but still exploitable on unpatched systems. |
| **addrof / fakeobj** | JS engine primitives: leak an object's address and craft a fake object at a chosen address. |
| **Arbitrary read/write (R/W)** | The ability to read or write any address — usually the goal before code execution. |
| **ASLR / KASLR** | Address space layout randomisation in userland / in the kernel. |
| **Baseband** | The modem processor and firmware that handle cellular communication. |
| **CFI / CFG** | Control-flow integrity (Control Flow Guard on Windows): restricts indirect call targets. |
| **Cross-cache attack** | Freeing a whole slab page so it can be reused by a different allocator cache. |
| **Double fetch** | The kernel reads user memory twice and the attacker changes it in between. |
| **Double free** | Freeing the same allocation twice, corrupting allocator state. |
| **Exploit chain** | Several exploits combined, e.g. renderer RCE + sandbox escape + kernel LPE. |
| **Fuzzing (coverage-guided / grammar-based)** | Automatically generating inputs; coverage-guided keeps inputs that reach new code, grammar-based generates valid structure. |
| **Harness** | The glue code that feeds fuzzer inputs into the target function or process. |
| **Heap grooming / feng shui / spray** | Shaping the heap layout with controlled allocations so corruption hits a useful object. |
| **Info leak** | A bug that discloses memory contents such as pointers, typically to defeat ASLR. |
| **Integer overflow / truncation** | Arithmetic wraps around or a value is cut to a smaller type, usually producing a wrong size. |
| **IOKit** | XNU's C++ driver framework; user clients expose a large kernel attack surface. |
| **ITW (in-the-wild)** | Exploited by real attackers, as opposed to found by researchers. |
| **JIT** | Just-in-time compiler in JS engines (TurboFan, DFG/FTL); optimisation bugs are a major bug class. |
| **LPE / EoP** | Local privilege escalation / elevation of privilege. |
| **Mojo / Binder / Mach / XPC / COM / ALPC** | IPC mechanisms of Chrome, Android, Apple and Windows — frequent sandbox escape surfaces. |
| **MTE (Memory Tagging Extension)** | ARMv8.5 feature that tags memory and pointers to detect UAF and overflows. |
| **Off-by-one** | A bound that is wrong by exactly one element, e.g. writing a single NUL byte too far. |
| **OOB (out-of-bounds)** | Reading or writing outside the bounds of a buffer. |
| **PAC (Pointer Authentication)** | ARMv8.3 feature that signs pointers with a cryptographic tag checked before use. |
| **Patch diffing** | Comparing binaries before and after a patch to locate the fixed vulnerability. |
| **Patch gap** | The delay between a fix existing upstream and reaching users' devices. |
| **PP / PPL (Protected Process / Light)** | Windows processes protected even from administrators; code injection into them is a security boundary bypass. |
| **PPL (Page Protection Layer)** | Apple layer above the XNU kernel that protects page tables and code signing state. |
| **Primitive** | A capability gained from a bug, e.g. arbitrary read/write, addrof or a controlled free. |
| **Race condition / TOCTOU** | The outcome depends on timing; time-of-check-to-time-of-use means a value changes between check and use. |
| **RCA (root cause analysis)** | Write-up that explains the exact cause of a bug, how it was fixed and how it was exploited. |
| **RCE** | Remote code execution. |
| **Renderer / browser process** | In Chrome-like browsers, sandboxed processes render web content; the browser process is privileged. |
| **ROP / JOP** | Return/jump-oriented programming: chaining existing code snippets (gadgets) instead of injecting code. |
| **Sandbox escape** | Moving from a restricted process (e.g. a renderer) to a more privileged context. |
| **Sanitizers (ASAN / TSAN / KASAN)** | Compiler instrumentation that detects memory errors and data races at runtime. |
| **Side channel / speculative execution** | Leaking data through timing or microarchitectural state, as in Spectre and Meltdown. |
| **SMEP / SMAP / PAN** | CPU features that stop the kernel from executing (SMEP) or accessing (SMAP, ARM PAN) user memory. |
| **Symbolic link / mount point / junction** | Windows redirection primitives abused to redirect privileged file or object operations. |
| **TEE / TrustZone** | ARM's secure world, running trusted apps (trustlets) isolated from the normal OS. |
| **tfp0** | iOS 'task for pid 0': a send right to the kernel task port, giving full kernel memory access. |
| **Token / impersonation** | Windows security context of a process/thread; impersonation lets a thread act as another user. |
| **Type confusion** | Code treats an object as a different type than it really is. |
| **UAF (use-after-free)** | Using memory after it was freed; the freed slot can be reclaimed with attacker-controlled data. |
| **Variant analysis** | Using a known bug to find similar bugs elsewhere in the same or other code. |
| **Weird machine** | Unintended computation built from a program's features, like FORCEDENTRY's JBIG2 logic gates. |
| **Zero-click** | Exploitation that needs no user interaction, e.g. via a received message or radio frame. |
