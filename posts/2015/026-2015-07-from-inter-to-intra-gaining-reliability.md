# 026 · From inter to intra: gaining reliability

🇧🇷 [Leia em português](026-2015-07-from-inter-to-intra-gaining-reliability.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-07-10 |
| **Author** | Chris Evans |
| **Reading time** | ~4 min (850 words) |
| **Type** | Exploit write-up |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Exploit reliability](../../TOPICS.md#techniques-exploit-reliability) |
| **Keywords** | `flash`, `shaders`, `intra-chunk` |
| **Original post** | https://projectzero.google/2015/07/from-inter-to-intra-gaining-reliability_10.html |

## Summary

Follow-up: re-examines the Flash bug 324 primitive and shows how to turn an inter-chunk corruption into an intra-chunk one, producing a deterministic exploit.

## Study checklist

- [ ] Intra-object vs. inter-object corruption
- [ ] Removing dependence on heap layout
- [ ] Flash shaders as an attack surface

## Read first

- [🟡 024 What is a "good" memory corruption vulnerability?](../../posts/2015/024-2015-06-what-is-good-memory-corruption.md "What is a 'good' memory corruption vulnerability?")

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/025-2015-07-when-int-is-new-short.md) · [Next post →](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.md)
