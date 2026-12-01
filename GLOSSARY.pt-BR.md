# Glossário

🇺🇸 [Read in English](GLOSSARY.md)

[Início](README.pt-BR.md) · [Trilhas de estudo](TRACKS.pt-BR.md) · [Índice por tema](TOPICS.pt-BR.md) · [Prática e ferramentas](PRACTICE.pt-BR.md) · [Referências](REFERENCES.pt-BR.md) · **Glossário**

| Termo | Significado |
|---|---|
| **0-day / n-day** | Vulnerabilidade desconhecida (ou sem patch) pelo fabricante quando explorada; um n-day já tem patch, mas ainda é explorável em sistemas desatualizados. |
| **addrof / fakeobj** | Primitivas de engines JS: vazar o endereço de um objeto e forjar um objeto falso num endereço escolhido. |
| **Arbitrary read/write (R/W)** | Capacidade de ler ou escrever em qualquer endereço — normalmente o objetivo antes da execução de código. |
| **ASLR / KASLR** | Randomização do layout de memória no userland / no kernel. |
| **Baseband** | O processador e firmware do modem que tratam a comunicação celular. |
| **CFI / CFG** | Control-flow integrity (Control Flow Guard no Windows): restringe os alvos de chamadas indiretas. |
| **Cross-cache attack** | Liberar uma página inteira de slab para ser reutilizada por outro cache do alocador. |
| **Double fetch** | O kernel lê a memória do usuário duas vezes e o atacante a altera no meio. |
| **Double free** | Liberar a mesma alocação duas vezes, corrompendo o estado do alocador. |
| **Exploit chain** | Vários exploits combinados, ex.: RCE no renderer + escape de sandbox + LPE no kernel. |
| **Fuzzing (coverage-guided / grammar-based)** | Gerar entradas automaticamente; coverage-guided guarda entradas que alcançam código novo, por gramática gera estrutura válida. |
| **Harness** | O código que entrega as entradas do fuzzer à função ou processo alvo. |
| **Heap grooming / feng shui / spray** | Moldar o layout do heap com alocações controladas para que a corrupção atinja um objeto útil. |
| **Info leak** | Bug que revela conteúdo de memória, como ponteiros, normalmente para derrotar o ASLR. |
| **Integer overflow / truncation** | A aritmética dá a volta ou o valor é cortado para um tipo menor, geralmente gerando um tamanho errado. |
| **IOKit** | Framework de drivers C++ do XNU; os user clients expõem uma grande superfície de ataque do kernel. |
| **ITW (in-the-wild)** | Explorado por atacantes reais, ao contrário de encontrado por pesquisadores. |
| **JIT** | Compilador just-in-time em engines JS (TurboFan, DFG/FTL); bugs de otimização são uma classe importante. |
| **LPE / EoP** | Escalada local de privilégios / elevação de privilégio. |
| **Mojo / Binder / Mach / XPC / COM / ALPC** | Mecanismos de IPC do Chrome, Android, Apple e Windows — superfícies frequentes de escape de sandbox. |
| **MTE (Memory Tagging Extension)** | Recurso do ARMv8.5 que marca memória e ponteiros para detectar UAF e overflows. |
| **Off-by-one** | Um limite errado em exatamente um elemento, ex.: escrever um único byte NUL a mais. |
| **OOB (out-of-bounds)** | Ler ou escrever fora dos limites de um buffer. |
| **PAC (Pointer Authentication)** | Recurso do ARMv8.3 que assina ponteiros com uma tag criptográfica verificada antes do uso. |
| **Patch diffing** | Comparar binários antes e depois de um patch para localizar a vulnerabilidade corrigida. |
| **Patch gap** | O atraso entre a correção existir upstream e chegar aos dispositivos dos usuários. |
| **PP / PPL (Protected Process / Light)** | Processos do Windows protegidos até de administradores; injetar código neles é um bypass de fronteira de segurança. |
| **PPL (Page Protection Layer)** | Camada da Apple acima do kernel XNU que protege page tables e o estado de code signing. |
| **Primitive** | Capacidade obtida a partir de um bug, ex.: leitura/escrita arbitrária, addrof ou um free controlado. |
| **Race condition / TOCTOU** | O resultado depende do tempo; time-of-check-to-time-of-use é quando um valor muda entre a checagem e o uso. |
| **RCA (root cause analysis)** | Análise que explica a causa exata de um bug, como foi corrigido e como foi explorado. |
| **RCE** | Execução remota de código. |
| **Renderer / browser process** | Em navegadores tipo Chrome, processos em sandbox renderizam a web; o browser process é privilegiado. |
| **ROP / JOP** | Return/jump-oriented programming: encadear trechos de código existentes (gadgets) em vez de injetar código. |
| **Sandbox escape** | Passar de um processo restrito (ex.: renderer) para um contexto mais privilegiado. |
| **Sanitizers (ASAN / TSAN / KASAN)** | Instrumentação do compilador que detecta erros de memória e data races em tempo de execução. |
| **Side channel / speculative execution** | Vazar dados por timing ou estado microarquitetural, como em Spectre e Meltdown. |
| **SMEP / SMAP / PAN** | Recursos da CPU que impedem o kernel de executar (SMEP) ou acessar (SMAP, PAN no ARM) memória de usuário. |
| **Symbolic link / mount point / junction** | Primitivas de redirecionamento do Windows abusadas para desviar operações privilegiadas em arquivos ou objetos. |
| **TEE / TrustZone** | O secure world do ARM, que roda trusted apps (trustlets) isolados do SO normal. |
| **tfp0** | 'task for pid 0' no iOS: um send right para o task port do kernel, dando acesso total à memória do kernel. |
| **Token / impersonation** | Contexto de segurança de processo/thread no Windows; impersonation permite agir como outro usuário. |
| **Type confusion** | O código trata um objeto como se fosse de outro tipo. |
| **UAF (use-after-free)** | Usar memória depois de liberada; o espaço liberado pode ser reocupado com dados do atacante. |
| **Variant analysis** | Usar um bug conhecido para achar bugs parecidos no mesmo código ou em outros. |
| **Weird machine** | Computação não intencional construída com recursos de um programa, como as portas lógicas JBIG2 do FORCEDENTRY. |
| **Zero-click** | Exploração que não exige interação do usuário, ex.: via mensagem recebida ou frame de rádio. |
