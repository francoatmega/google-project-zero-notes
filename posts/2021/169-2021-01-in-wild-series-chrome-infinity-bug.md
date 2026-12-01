# 169 · In-the-Wild Series: Chrome Infinity Bug

🇧🇷 [Leia em português](169-2021-01-in-wild-series-chrome-infinity-bug.pt-BR.md)

| | |
|---|---|
| **Date** | 2021-01-12 |
| **Author** | Sergei Glazunov |
| **Reading time** | ~19 min (4256 words) |
| **Type** | In-the-wild analysis |
| **Difficulty** | 🔴 Advanced |
| **Platforms** | [Cross-platform](../../TOPICS.md#platforms-multi) |
| **Components** | [JavaScript engine / JIT](../../TOPICS.md#components-js-engine), [Browser](../../TOPICS.md#components-browser) |
| **Bug classes** | [JIT compiler bug](../../TOPICS.md#bug_classes-jit-bug), [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Variant analysis](../../TOPICS.md#techniques-variant-analysis), [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `v8`, `turbofan`, `induction-variable`, `infinity`, `in-the-wild-series` |
| **CVEs** | [CVE-2019-13764](https://www.cve.org/CVERecord?id=CVE-2019-13764) |
| **Series** | [In-the-Wild Series (2020 watering hole)](../../README.md#series-itw-series-2020) — part 3 of 7 · ← [previous part](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.md) · [next part](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.md) → |
| **Original post** | https://projectzero.google/2021/01/in-wild-series-chrome-infinity-bug.html |

## Summary

An induction variable analysis bug in TurboFan involving Infinity, with three successive patches and the variants they allowed.

## Study checklist

- [ ] Typer and range analysis
- [ ] Loop induction variables
- [ ] Incomplete patches

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Google v8CTF](https://google.github.io/security-research/v8ctf/rules.html) — Google's live V8 exploitation program; past submissions are real-world JIT/renderer exploits to study. <sub>CTF / wargame · advanced</sub>
- [Chrome Browser Exploitation series (Jack Halon)](https://jhalon.github.io/chrome-browser-exploitation-1/) — Three-part introduction to V8 internals, TurboFan and exploiting a real JIT bug. <sub>reading · intermediate</sub>
- [Attacking JavaScript Engines (Phrack 70)](https://phrack.org/issues/70/3.html) — saelo's foundational paper on JavaScriptCore internals and the addrof/fakeobj exploitation pattern. <sub>reading · intermediate</sub>

## Read first

- [🔴 110 Virtually Unlimited Memory: Escaping the Chrome Sandbox](../../posts/2019/110-2019-04-virtually-unlimited-memory-escaping.md "Virtually Unlimited Memory: Escaping the Chrome Sandbox")
- [🔴 168 In-the-Wild Series: Chrome Exploits](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.md "In-the-Wild Series: Chrome Exploits")

## Read next (later posts that cite this one)

- [🟢 171 Introducing the In-the-Wild Series](../../posts/2021/171-2021-01-introducing-in-wild-series.md "Introducing the In-the-Wild Series")
- [🟡 176 Déjà vu-lnerability](../../posts/2021/176-2021-02-deja-vu-lnerability.md "Déjà vu-lnerability")

<details><summary>Sections of the original post</summary>

- Brief introduction to typer bugs
- Induction variable analysis
- Exploitation
- Patch 1
- Patch 2
- Patch 3
- Conclusion

</details>

## External references cited

**Blog post / write-up**

- [CTFs](https://www.jaybosamiya.com/blog/2019/01/02/krautflare/)
- [Circumventing chromes hardening of typer bugs](https://doar-e.github.io/blog/2019/05/09/circumventing-chromes-hardening-of-typer-bugs/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2021/168-2021-01-in-wild-series-chrome-exploits.md) · [Next post →](../../posts/2021/170-2021-01-in-wild-series-windows-exploits.md)
