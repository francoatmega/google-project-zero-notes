# 136 · A day^W^W Several months in the life of Project Zero - Part 2: The Chrome exploit of suffering

🇧🇷 [Leia em português](136-2020-02-several-months-in-life-of-part2.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-02-11 |
| **Author** | Sergei Glazunov and Mark Brand |
| **Reading time** | ~18 min (4241 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Android](../../TOPICS.md#platforms-android) |
| **Components** | [Browser](../../TOPICS.md#components-browser), [Network stack & protocols](../../TOPICS.md#components-network) |
| **Bug classes** | [Use-after-free](../../TOPICS.md#bug_classes-use-after-free) |
| **Techniques** | [Heap grooming / feng shui](../../TOPICS.md#techniques-heap-grooming), [Arbitrary read/write primitive](../../TOPICS.md#techniques-arbitrary-rw) |
| **Keywords** | `chrome`, `partitionalloc`, `websocketframe`, `stl-containers` |
| **Series** | [Several months in the life of Project Zero](../../README.md#series-chrome-suffering) — part 2 of 2 · ← [previous part](../../posts/2020/135-2020-02-several-months-in-life-of-part1.md) |
| **Original post** | https://projectzero.google/2020/02/several-months-in-life-of-part2.html |

## Summary

Exploiting the HttpCache bug: target objects (STL containers, WebSocketFrame), allocation patterns, infoleak and code execution in the network stack.

## Study checklist

- [ ] Exploiting bugs in the network stack
- [ ] Heap shaping with PartitionAlloc
- [ ] Infoleak and code execution

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Introduction to SpiderMonkey exploitation (doar-e)](https://doar-e.github.io/blog/2018/11/19/introduction-to-spidermonkey-exploitation/) — Detailed walkthrough of exploiting a JS engine bug in Firefox, from primitives to code execution. <sub>reading · intermediate</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>

## Read first

- [🟡 135 A day^W^W Several months in the life of Project Zero - Part 1: The Chrome bug of suffering](../../posts/2020/135-2020-02-several-months-in-life-of-part1.md "A day^W^W Several months in the life of Project Zero - Part 1: The Chrome bug of suffering")

<details><summary>Sections of the original post</summary>

- Introduction
- Chapter 4. The Exploit.
- NetToMojoPendingBuffer
- Going after STL containers.
- WatcherDispatcher.
- WebSocketFrame
- Allocation Patterns
- Infoleak
- Code Execution
- Recap: Component breakdown
- Chapter 5. More reliable exploit
- Cookie-based heap grooming
- Chapter 6. Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/135-2020-02-several-months-in-life-of-part1.md) · [Next post →](../../posts/2020/137-2020-02-mitigations-are-attack-surface-too.md)
