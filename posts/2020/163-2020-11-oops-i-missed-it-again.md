# 163 · Oops, I missed it again!

🇧🇷 [Leia em português](163-2020-11-oops-i-missed-it-again.pt-BR.md)

| | |
|---|---|
| **Date** | 2020-11-13 |
| **Author** | Brandon Azad |
| **Reading time** | ~9 min (1960 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Bug classes** | [Out-of-bounds access](../../TOPICS.md#bug_classes-out-of-bounds) |
| **Techniques** | [Code review / auditing](../../TOPICS.md#techniques-code-review), [Variant analysis](../../TOPICS.md#techniques-variant-analysis), [Patch diffing / analysis](../../TOPICS.md#techniques-patch-analysis) |
| **Keywords** | `xnu`, `copy-paste-bugs`, `methodology` |
| **Original post** | https://projectzero.google/2020/11/oops-i-missed-it-again.html |

## Summary

Short account by Brandon Azad of missing a bug that was in plain sight until he saw the patch, discussing copypasta and XNU code analysis.

## Study checklist

- [ ] Bias in code auditing
- [ ] Copy-paste bugs
- [ ] Learning from patches

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>
- [XNU source code (apple-oss-distributions)](https://github.com/apple-oss-distributions/xnu) — Apple's open-source kernel: read the Mach, IOKit and VM code discussed in the posts. <sub>reading · advanced</sub>

## Read first

- [🔴 069 Exception-oriented exploitation on iOS](../../posts/2017/069-2017-04-exception-oriented-exploitation-on-ios.md "Exception-oriented exploitation on iOS")
- [🔴 150 One Byte to rule them all](../../posts/2020/150-2020-07-one-byte-to-rule-them-all.md "One Byte to rule them all")

<details><summary>Sections of the original post</summary>

- Some suspicious code
- Once more, with symbols
- Another recipe for copypasta
- Conclusion

</details>

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2020/162-2020-10-enter-the-vault-auth-issues-hashicorp-vault.md) · [Next post →](../../posts/2020/164-2020-12-an-ios-zero-click-radio-proximity.md)
