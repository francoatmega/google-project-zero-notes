# 207 · DER Entitlements: The (Brief) Return of the Psychic Paper

🇧🇷 [Leia em português](207-2023-01-der-entitlements-brief-return-of.pt-BR.md)

| | |
|---|---|
| **Date** | 2023-01-12 |
| **Author** | Ivan Fratric |
| **Reading time** | ~19 min (4481 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟡 Intermediate |
| **Platforms** | [iOS](../../TOPICS.md#platforms-ios), [macOS](../../TOPICS.md#platforms-macos) |
| **Components** | [OS services & daemons](../../TOPICS.md#components-os-services) |
| **Bug classes** | [Logic bug](../../TOPICS.md#bug_classes-logic-bug) |
| **Techniques** | [Parser differentials](../../TOPICS.md#techniques-parser-differential) |
| **Keywords** | `entitlements`, `der`, `code-signing`, `psychic-paper` |
| **CVEs** | [CVE-2022-42855](https://www.cve.org/CVERecord?id=CVE-2022-42855) |
| **Original post** | https://projectzero.google/2023/01/der-entitlements-brief-return-of.html |

## Summary

A bug in DER entitlement parsing (libCoreEntitlements) that allowed having different entitlements for different verifiers.

## Study checklist

- [ ] Entitlements and code signing
- [ ] Parser differentials
- [ ] DER encoding

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [*OS Internals (Jonathan Levin)](https://newosxbook.com/) — The reference books and tools (jtool) on macOS/iOS internals and security. <sub>reading · intermediate</sub>

<details><summary>Sections of the original post</summary>

- DER Entitlements
- How entitlements are checked
- libCoreEntitlements
- Interlude: SHA1 Collisions
- The actual bug
- Exploitation
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [X.690 standard](https://www.itu.int/ITU-T/studygroups/com17/languages/X.690-0207.pdf)
- [SHA-1 is a Shambles](https://eprint.iacr.org/2020/014.pdf)

**Talk / slides / video**

- [Here](https://www.blackhat.com/us-22/briefings/schedule/index.html#xmpp-stanza-smuggling-or-how-i-hacked-zoom-26618)
- [here (YouTube)](https://www.youtube.com/watch?v=ERaRNsvCBrw)

**Blog post / write-up**

- [Psychic Paper](https://blog.siguza.net/psychicpaper/)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2022/206-2022-12-exploiting-CVE-2022-42703-bringing-back-the-stack-attack.md) · [Next post →](../../posts/2023/208-2023-01-exploiting-null-dereferences-in-linux.md)
