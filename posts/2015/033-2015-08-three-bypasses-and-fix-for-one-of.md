# 033 · Three bypasses and a fix for one of Flash's Vector.<*> mitigations

🇧🇷 [Leia em português](033-2015-08-three-bypasses-and-fix-for-one-of.pt-BR.md)

| | |
|---|---|
| **Date** | 2015-08-19 |
| **Author** | Chris Evans |
| **Reading time** | ~7 min (1701 words) |
| **Type** | Mitigation analysis |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [Plugins (Flash, Reader)](../../TOPICS.md#components-plugin) |
| **Techniques** | [Mitigation bypass](../../TOPICS.md#techniques-mitigation-bypass) |
| **Keywords** | `flash`, `vector-length`, `cookie` |
| **Original post** | https://projectzero.google/2015/08/three-bypasses-and-fix-for-one-of.html |

## Summary

Shows three ways to bypass the first implementation of Flash's Vector length check, and how it was fixed, illustrating the natural iteration of new mitigations.

## Study checklist

- [ ] Critical evaluation of mitigations
- [ ] Bypassing cookies/checksums
- [ ] Iterating and hardening mitigations

## Read first

- [🟡 027 Significant Flash exploit mitigations are live in v18.0.0.209](../../posts/2015/027-2015-07-significant-flash-exploit-mitigations.md "Significant Flash exploit mitigations are live in v18.0.0.209")

## External references cited

**Talk / slides / video**

- [Pwnium 2 use-after-free exploit](http://conference.hitb.org/hitbsecconf2012kul/materials/D2T1%20-%20Chris%20Evans%20-%20Element%201337%20in%20the%20Periodic%20Table%20-%20Pwnium.pdf)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2015/032-2015-08-attacking-ecmascript-engines-with.md) · [Next post →](../../posts/2015/034-2015-08-one-font-vulnerability-to-rule-them-all.md)
