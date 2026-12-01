# 222 · The Windows Registry Adventure #3: Learning resources

🇧🇷 [Leia em português](222-2024-06-the-windows-registry-adventure-3.pt-BR.md)

| | |
|---|---|
| **Date** | 2024-06-27 |
| **Author** | Mateusz Jurczyk |
| **Reading time** | ~29 min (6668 words) |
| **Type** | Vulnerability research |
| **Difficulty** | 🟢 Beginner |
| **Platforms** | [Windows](../../TOPICS.md#platforms-windows) |
| **Components** | [Kernel](../../TOPICS.md#components-kernel) |
| **Techniques** | [Reverse engineering](../../TOPICS.md#techniques-reverse-engineering) |
| **Keywords** | `registry`, `learning-resources`, `pdb-symbols`, `windows-registry-adventure` |
| **CVEs** | [CVE-2016-0070](https://www.cve.org/CVERecord?id=CVE-2016-0070) |
| **Series** | [The Windows Registry Adventure](../../README.md#series-windows-registry-adventure) — part 3 of 8 · ← [previous part](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md) · [next part](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md) → |
| **Original post** | https://projectzero.google/2024/06/the-windows-registry-adventure-3.html |

## Summary

An exhaustive list of sources about the Registry: docs, blogs, papers, open-source software, headers, books, patents and PDB symbols.

## Study checklist

- [ ] How to research closed-source targets
- [ ] Documentation sources

## Hands-on practice

Resources picked from the [practice catalog](../../PRACTICE.md) by bug class, technique and platform.

- [Nightmare (guyinatuxedo)](https://guyinatuxedo.github.io/) — An intro to binary exploitation/reversing built around solved CTF challenges, organised by technique. <sub>course · beginner</sub>
- [Connor McGarr's blog](https://connormcgarr.github.io/) — Deep posts on modern Windows kernel and browser exploitation (CFG, CET, HVCI, kCFG, VBS). <sub>reading · advanced</sub>
- [HackSys Extreme Vulnerable Driver (HEVD)](https://github.com/hacksysteam/HackSysExtremeVulnerableDriver) — Intentionally vulnerable Windows driver with stack/pool overflows, UAF, type confusion, double fetch and more. <sub>lab · intermediate</sub>

## Read first

- [🟢 219 The Windows Registry Adventure #2: A brief history of the feature](../../posts/2024/219-2024-04-the-windows-registry-adventure-2.md "The Windows Registry Adventure #2: A brief history of the feature")

## Read next (later posts that cite this one)

- [🟡 224 The Windows Registry Adventure #4: Hives and the registry layout](../../posts/2024/224-2024-10-the-windows-registry-adventure-4-hives.md "The Windows Registry Adventure #4: Hives and the registry layout")
- [🟡 229 The Windows Registry Adventure #5: The regf file format](../../posts/2024/229-2024-12-the-windows-registry-adventure-5-regf.md "The Windows Registry Adventure #5: The regf file format")

<details><summary>Sections of the original post</summary>

- Microsoft Learn
- Blogs and online resources
- Academic papers and presentations
- Open-source software
- SDK Headers
- Security research
- Books
- Patents
- Manual analysis
- 🔑 Public symbols (PDB)
- Debug/Checked builds of Windows
- Debugging and experimentation
- Extended Regedit alternatives
- Process Monitor
- 🔑 WinDbg and the !reg extension
- Conclusion

</details>

## External references cited

**Paper / PDF**

- [Forensic analysis of unallocated space in Windows registry hive files](http://sentinelchicken.com/data/JolantaThomassenDISSERTATION.pdf)
- [The internal structure of the Windows Registry](https://web.archive.org/web/20090529202753/http://amnesia.gtisc.gatech.edu/~moyix/suzibandit.ltd.uk/MSc/Registry%20Structure%20-%20Main%20V4.pdf)
- [The Windows NT Registry File Format](http://www.sentinelchicken.com/data/TheWindowsNTRegistryFileFormat.pdf)
- [Windows Kernel Internals: NT Registry Implementation](https://www.i.u-tokyo.ac.jp/edu/training/ss/lecture/new-documents/Lectures/09-Registry/Registry.pdf)

**Talk / slides / video**

- [Reversing Without Reversing](https://www.youtube.com/watch?v=2D9ExVc0G10)
- [Case study of recent Windows vulnerabilities](https://j00ru.vexillium.org/slides/2010/confidence.pdf)

**Blog post / write-up**

- [Inside the Windows NT Registry](https://www.itprotoday.com/windows-78/inside-windows-nt-registry)
- [Push the Red Button](https://moyix.blogspot.com/search/label/registry)
- [Windows Incident Response](https://windowsir.blogspot.com/search/label/Registry)
- [Containerized registry hives in Windows](https://dfir.ru/2020/08/15/containerized-registry-hives-in-windows/)
- [Digging Up the Past: Windows Registry Forensics Revisited](https://www.mandiant.com/resources/blog/digging-up-the-past-windows-registry-forensics-revisited)
- [Creating Registry Links](https://scorpiosoftware.net/2020/07/17/creating-registry-links/)
- [Mysteries of the Registry](https://scorpiosoftware.net/2022/04/15/mysteries-of-the-registry/)
- [The Old New Thing](https://devblogs.microsoft.com/oldnewthing/)
- [Why is a registry file called a hive?](https://devblogs.microsoft.com/oldnewthing/20030808-00/?p=42943)
- [The long and sad story of the Shell Folders key](https://devblogs.microsoft.com/oldnewthing/20031103-00/?p=41973)
- [Beware of non-null-terminated registry strings](https://devblogs.microsoft.com/oldnewthing/20040824-00/?p=38063)
- [The performance cost of reading a registry key](https://devblogs.microsoft.com/oldnewthing/20060222-11/?p=32193)
- [The .Default user is not the default user](https://devblogs.microsoft.com/oldnewthing/20070302-00/?p=27783)
- [Why are INI files deprecated in favor of the registry?](https://devblogs.microsoft.com/oldnewthing/20071126-00/?p=24383)
- [How did registry keys work in 16-bit Windows?](https://devblogs.microsoft.com/oldnewthing/20080117-00/?p=23783)
- [Why do registry keys have a default value?](https://devblogs.microsoft.com/oldnewthing/20080118-00/?p=23773)
- [Why can’t you apply ACLs to registry values?](https://devblogs.microsoft.com/oldnewthing/20090123-00/?p=19403)
- [What is the terminology for describing the various parts of the registry?](https://devblogs.microsoft.com/oldnewthing/20090204-00/?p=19263)
- [What the various registry data types mean is different from how they are handled](https://devblogs.microsoft.com/oldnewthing/20090205-00/?p=19243)
- [The inability to lock someone out of the registry is a feature, not a bug](https://devblogs.microsoft.com/oldnewthing/20090326-00/?p=18703)
- [Why is there the message '!Do not use this registry key' in the registry?](https://devblogs.microsoft.com/oldnewthing/20110322-00/?p=11163)
- [Why is the registry a hierarchical database instead of a relational one?](https://devblogs.microsoft.com/oldnewthing/20110907-00/?p=9713)
- [Cheap amusement: Searching for spelling errors in the registry](https://devblogs.microsoft.com/oldnewthing/20120510-00/?p=7663)
- [What was the registry like in 16-bit Windows?](https://devblogs.microsoft.com/oldnewthing/20120521-00/?p=7573)
- [Why does RegOpenKey sometimes (but not always) fail if I use two backslashes instead of one?](https://devblogs.microsoft.com/oldnewthing/20121004-00/?p=6413)
- [Why do I get notified for changes to HKEY_CLASSES_ROOT when nobody is writing to HKEY_CLASSES_ROOT?](https://devblogs.microsoft.com/oldnewthing/20121205-00/?p=5913)
- [RegNotifyChangeKeyValue sucks less](https://devblogs.microsoft.com/oldnewthing/20150226-00/?p=44583)
- [So how bad is it that I’m calling RegOpenKey instead of RegOpenKeyEx?](https://devblogs.microsoft.com/oldnewthing/20160120-00/?p=92892)
- [How can I change a registry key from within the debugger?](https://devblogs.microsoft.com/oldnewthing/20160908-00/?p=94275)
- [If I simply want to create a registry key but don’t intend to do anything else with it, what security access mask should](https://devblogs.microsoft.com/oldnewthing/20161128-00/?p=94815)
- [Diagnosing why you cannot create a stable subkey under a volatile parent key](https://devblogs.microsoft.com/oldnewthing/20170525-00/?p=96225)
- [How can I programmatically inspect and manipulate a registry hive file without mounting it?](https://devblogs.microsoft.com/oldnewthing/20181015-00/?p=99975)
- [It rather involved being on the other side of this airtight hatchway: Messing with somebody’s registry](https://devblogs.microsoft.com/oldnewthing/20190109-00/?p=100665)
- [Why doesn’t RegSetKeySecurity propagate inheritable ACEs, but SetSecurityInfo does?](https://devblogs.microsoft.com/oldnewthing/20200102-00/?p=103287)
- [The sad but short story of the SM_AccessoriesName registry value](https://devblogs.microsoft.com/oldnewthing/20200310-00/?p=103549)
- [Why does Reg­Notify­Change­Key­Value stop notifying once the key is deleted?](https://devblogs.microsoft.com/oldnewthing/20200507-00/?p=103733)
- [How can I emulate the REG_NOTIFY_THREAD_AGNOSTIC flag on systems that don’t support it? part 1](https://devblogs.microsoft.com/oldnewthing/20201221-00/?p=104574)
- [How can I emulate the REG_NOTIFY_THREAD_AGNOSTIC flag on systems that don’t support it? part 2](https://devblogs.microsoft.com/oldnewthing/20201222-00/?p=104582)
- [How can I emulate the REG_NOTIFY_THREAD_AGNOSTIC flag on systems that don’t support it? part 3](https://devblogs.microsoft.com/oldnewthing/20201223-00/?p=104584)
- [How can I emulate the REG_NOTIFY_THREAD_AGNOSTIC flag on systems that don’t support it? part 4](https://devblogs.microsoft.com/oldnewthing/20201224-00/?p=104599)
- [How can I emulate the REG_NOTIFY_THREAD_AGNOSTIC flag on systems that don’t support it? part 5](https://devblogs.microsoft.com/oldnewthing/20201225-00/?p=104602)
- [The history of passing a null pointer as the key name to Reg­Open­Key­Ex](https://devblogs.microsoft.com/oldnewthing/20210723-00/?p=105479)
- [On the failed unrealized promise of Reg­Override­Predef­Key](https://devblogs.microsoft.com/oldnewthing/20231020-00/?p=108911)
- [Recovering deleted data from the Windows registry](http://sentinelchicken.com/research/registry_recovery/)
- [Microsoft Kernel Integer Overflow Vulnerability](https://www.fortinet.com/blog/threat-research/microsoft-kernel-integer-overflow-vulnerability)

---
[⬅ Back to index](../../README.md) · [← Previous post](../../posts/2024/221-2024-06-project-naptime.md) · [Next post →](../../posts/2024/223-2024-10-effective-fuzzing-dav1d-case-study.md)
