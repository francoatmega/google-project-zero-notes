#!/usr/bin/env python3
"""Generate every Markdown page (English default + Brazilian Portuguese) from data/.

Usage: python3 tools/build.py

Source of truth:
  data/posts/*.json   one file per blog post (summary, topics, classification, references)
  data/taxonomy.json  labels for the controlled vocabularies (en/pt)
  data/series.json    multi-part series
  data/tracks.json    learning tracks
  data/practice.json  curated practice resources (CTFs, labs, courses, tools)
  data/tools.json     tools published by github.com/googleprojectzero
  data/glossary.json  glossary
"""
import collections
import json
import math
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ORG = "https://github.com/googleprojectzero"
BLOG = "https://projectzero.google/"

load = lambda name: json.loads((DATA / name).read_text())
POSTS = sorted((json.loads(p.read_text()) for p in (DATA / "posts").glob("*.json")), key=lambda p: p["id"])
BY_ID = {p["id"]: p for p in POSTS}
TAX = load("taxonomy.json")
SERIES = load("series.json")
TRACKS = load("tracks.json")
PRACTICE = load("practice.json")
PRACTICE_BY_ID = {x["id"]: x for x in PRACTICE}
TOOLS = load("tools.json")
GLOSSARY = load("glossary.json")
DIMS = ["platforms", "components", "bug_classes", "techniques"]
LEVELS = ["beginner", "intermediate", "advanced"]

SERIES_OF = {}
for s in SERIES:
    for i, pid in enumerate(s["posts"]):
        SERIES_OF.setdefault(pid, (s, i))

CITED_BY = collections.defaultdict(list)
for p in POSTS:
    for c in p["cites"]:
        CITED_BY[c].append(p["id"])

TOOLS_OF = collections.defaultdict(list)
for t in TOOLS:
    for pid in t["posts"]:
        TOOLS_OF[pid].append(t)

# --------------------------------------------------------------------------- i18n
T = {
    "en": {
        "suffix": "", "other": "pt", "switch": "🇧🇷 [Leia em português]({})",
        "date": "Date", "author": "Author", "reading": "Reading time", "words": "words", "min": "min",
        "kind": "Type", "difficulty": "Difficulty", "platforms": "Platforms", "components": "Components",
        "bug_classes": "Bug classes", "techniques": "Techniques", "keywords": "Keywords", "cves": "CVEs",
        "series": "Series", "part": "part {} of {}", "original": "Original post",
        "summary": "Summary", "checklist": "Study checklist", "practice": "Hands-on practice",
        "practice_intro": "Resources picked from the [practice catalog]({}) by bug class, technique and platform.",
        "p0tools": "Project Zero tools used in this post",
        "read_first": "Read first", "read_next": "Read next (later posts that cite this one)",
        "sections": "Sections of the original post", "refs": "External references cited",
        "cited_pz": "Project Zero posts cited", "back": "Back to index", "prev": "Previous post", "next": "Next post",
        "ref_kinds": {"paper": "Paper / PDF", "talk": "Talk / slides / video", "blog": "Blog post / write-up", "pz": "Project Zero RCA / material"},
        "series_prev": "previous part", "series_next": "next part",
        "level_of": {"course": "course", "lab": "lab", "ctf": "CTF / wargame", "tool": "tool", "reading": "reading"},
    },
    "pt": {
        "suffix": ".pt-BR", "other": "en", "switch": "🇺🇸 [Read in English]({})",
        "date": "Data", "author": "Autor", "reading": "Tempo de leitura", "words": "palavras", "min": "min",
        "kind": "Tipo", "difficulty": "Dificuldade", "platforms": "Plataformas", "components": "Componentes",
        "bug_classes": "Classes de bug", "techniques": "Técnicas", "keywords": "Palavras-chave", "cves": "CVEs",
        "series": "Série", "part": "parte {} de {}", "original": "Post original",
        "summary": "Resumo", "checklist": "Checklist de estudo", "practice": "Prática",
        "practice_intro": "Recursos escolhidos do [catálogo de prática]({}) pela classe de bug, técnica e plataforma.",
        "p0tools": "Ferramentas do Project Zero usadas neste post",
        "read_first": "Leia antes", "read_next": "Leia depois (posts posteriores que citam este)",
        "sections": "Seções do post original", "refs": "Referências externas citadas",
        "cited_pz": "Posts do Project Zero citados", "back": "Voltar ao índice", "prev": "Post anterior", "next": "Próximo post",
        "ref_kinds": {"paper": "Paper / PDF", "talk": "Talk / slides / vídeo", "blog": "Blog post / write-up", "pz": "RCA / material do Project Zero"},
        "series_prev": "parte anterior", "series_next": "próxima parte",
        "level_of": {"course": "curso", "lab": "lab", "ctf": "CTF / wargame", "tool": "ferramenta", "reading": "leitura"},
    },
}


def page(name, lang):
    """File name of a top-level page in the given language."""
    return f"{name}{T[lang]['suffix']}.md"


def post_path(p, lang):
    return f"posts/{p['date'][:4]}/{p['file']}{T[lang]['suffix']}.md"


def rel_from_post(target):
    return f"../../{target}"


def label(dim, key, lang):
    return TAX[dim][key][lang]


def diff_icon(p):
    return TAX["difficulty"][p["difficulty"]]["icon"]


def title_of(p, lang):
    return p["title"] if lang == "en" else p["title_pt"]


def first_sentence(text, limit=170):
    s = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", text.strip())[0]
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0] + "…"
    return s


def md_escape_cell(s):
    return s.replace("|", "\\|")


def link_title(s):
    return s.replace('"', "'")


def plink(p, lang, base="", show_title=False):
    """Compact link to a post: '🔴 017' with the title as hover text."""
    text = f"{diff_icon(p)} {p['id']:03d}"
    if show_title:
        text += f" {title_of(p, lang)}"
    return f'[{text}]({base}{post_path(p, lang)} "{link_title(title_of(p, lang))}")'


def topic_anchor(dim, key):
    return f"{dim}-{key}"


def topic_link(dim, key, lang, base=""):
    return f"[{label(dim, key, lang)}]({base}{page('TOPICS', lang)}#{topic_anchor(dim, key)})"


# --------------------------------------------------------------------------- practice matching
# Rare classifications (e.g. side-channel) say more about a post than common ones
# (e.g. kernel, privesc), so each match is weighted by inverse document frequency.
_DF = collections.Counter((d, v) for p in POSTS for d in ("components", "bug_classes", "techniques") for v in p[d])
IDF = {k: 1 + math.log(len(POSTS) / c) for k, c in _DF.items()}


def practice_for(p, n=3):
    if p["kind"] == "policy":
        return []
    scored = []
    for x in PRACTICE:
        m = x["match"]
        if not m:
            continue
        if m.get("platforms") and not set(m["platforms"]) & set(p["platforms"]):
            continue
        req = m.get("require", {})
        if "kinds" in req and p["kind"] not in req["kinds"]:
            continue
        if any(not set(v) & set(p[k]) for k, v in req.items() if k != "kinds"):
            continue
        score =sum(IDF[(d, v)] for d in ("components", "bug_classes", "techniques") for v in set(m.get(d, [])) & set(p[d]))
        if score == 0:
            continue
        score += 0.5 if x["level"] == p["difficulty"] else 0
        scored.append((-score, x["id"]))
    return [PRACTICE_BY_ID[i] for _, i in sorted(scored)[:n]]


def practice_line(x, lang, base):
    t = T[lang]
    return f"- [{x['name']}]({x['url']}) — {x[lang]} <sub>{t['level_of'][x['type']]} · {label('difficulty', x['level'], lang).lower()}</sub>"


# --------------------------------------------------------------------------- post pages
def render_post(p, lang):
    t = T[lang]
    other = T[t["other"]]
    base = "../../"
    out = []
    out.append(f"# {p['id']:03d} · {p['title']}\n")
    if lang == "pt":
        out.append(f"> **{p['title_pt']}**\n")
    out.append(t["switch"].format(pathlib.Path(post_path(p, t["other"])).name) + "\n")

    rows = [
        (t["date"], p["date"]),
        (t["author"], p["author"]),
        (t["reading"], f"~{max(1, round(p['words'] / 230))} {t['min']} ({p['words']} {t['words']})"),
        (t["kind"], label("kind", p["kind"], lang)),
        (t["difficulty"], f"{diff_icon(p)} {label('difficulty', p['difficulty'], lang)}"),
    ]
    for d in DIMS:
        if p[d]:
            rows.append((t[d], ", ".join(topic_link(d, k, lang, base) for k in p[d])))
    if p["keywords"]:
        rows.append((t["keywords"], ", ".join(f"`{k}`" for k in p["keywords"])))
    if p["cves"]:
        rows.append((t["cves"], ", ".join(f"[{c}](https://www.cve.org/CVERecord?id={c})" for c in p["cves"])))
    if p["id"] in SERIES_OF:
        s, i = SERIES_OF[p["id"]]
        nav = []
        if i > 0:
            nav.append(f"← [{t['series_prev']}]({base}{post_path(BY_ID[s['posts'][i - 1]], lang)})")
        if i + 1 < len(s["posts"]):
            nav.append(f"[{t['series_next']}]({base}{post_path(BY_ID[s['posts'][i + 1]], lang)}) →")
        rows.append((t["series"], f"[{s[lang]}]({base}{page('README', lang)}#series-{s['id']}) — {t['part'].format(i + 1, len(s['posts']))}" + (" · " + " · ".join(nav) if nav else "")))
    rows.append((t["original"], p["url"]))
    out.append("| | |\n|---|---|")
    out += [f"| **{k}** | {md_escape_cell(v)} |" for k, v in rows]
    out.append("")

    out.append(f"## {t['summary']}\n\n{p['summary'][lang]}\n")
    out.append(f"## {t['checklist']}\n")
    out += [f"- [ ] {x}" for x in p["topics"][lang]]
    out.append("")

    prac = practice_for(p)
    tools = TOOLS_OF.get(p["id"], [])
    if prac or tools:
        out.append(f"## {t['practice']}\n")
        if prac:
            out.append(t["practice_intro"].format(base + page("PRACTICE", lang)) + "\n")
            out += [practice_line(x, lang, base) for x in prac]
            out.append("")
        if tools:
            out.append(f"**{t['p0tools']}:**\n")
            out += [f"- [googleprojectzero/{x['name']}]({x['url']}) — {x[lang]}" for x in tools]
            out.append("")

    before = [c for c in p["cites"] if c < p["id"]]
    if p["id"] in SERIES_OF:
        s, i = SERIES_OF[p["id"]]
        if i > 0 and s["posts"][i - 1] not in before:
            before.insert(0, s["posts"][i - 1])
    if before:
        out.append(f"## {t['read_first']}\n")
        out += [f"- {plink(BY_ID[c], lang, base, True)}" for c in before if c in BY_ID]
        out.append("")
    later = [c for c in CITED_BY.get(p["id"], []) if c > p["id"]]
    if later:
        out.append(f"## {t['read_next']}\n")
        out += [f"- {plink(BY_ID[c], lang, base, True)}" for c in later]
        out.append("")

    if p["sections"]:
        out.append(f"<details><summary>{t['sections']}</summary>\n")
        out += [f"- {s}" for s in p["sections"]]
        out.append("\n</details>\n")

    if p["references"]:
        out.append(f"## {t['refs']}\n")
        groups = collections.defaultdict(list)
        for r in p["references"]:
            groups[r["kind"]].append(r)
        for k in ("paper", "talk", "blog", "pz"):
            if groups[k]:
                out.append(f"**{t['ref_kinds'][k]}**\n")
                out += [f"- [{r['label']}]({r['url']})" for r in groups[k]]
                out.append("")

    nav = [f"[⬅ {t['back']}]({base}{page('README', lang)})"]
    if p["id"] - 1 in BY_ID:
        nav.append(f"[← {t['prev']}]({base}{post_path(BY_ID[p['id'] - 1], lang)})")
    if p["id"] + 1 in BY_ID:
        nav.append(f"[{t['next']} →]({base}{post_path(BY_ID[p['id'] + 1], lang)})")
    out.append("---\n" + " · ".join(nav) + "\n")
    return "\n".join(out)


# --------------------------------------------------------------------------- top-level pages
NAV = {
    "en": [("README", "Home"), ("TRACKS", "Learning tracks"), ("TOPICS", "Topic index"), ("PRACTICE", "Practice & tools"), ("REFERENCES", "References"), ("GLOSSARY", "Glossary")],
    "pt": [("README", "Início"), ("TRACKS", "Trilhas de estudo"), ("TOPICS", "Índice por tema"), ("PRACTICE", "Prática e ferramentas"), ("REFERENCES", "Referências"), ("GLOSSARY", "Glossário")],
}


def header(name, lang, title):
    t = T[lang]
    nav = " · ".join(f"**{txt}**" if n == name else f"[{txt}]({page(n, lang)})" for n, txt in NAV[lang])
    return f"# {title}\n\n{t['switch'].format(page(name, t['other']))}\n\n{nav}\n"


def render_readme(lang):
    en = lang == "en"
    first, last = POSTS[0]["date"], POSTS[-1]["date"]
    out = [header("README", lang, "Google Project Zero — Study Guide" if en else "Google Project Zero — Guia de Estudos")]
    if en:
        out.append(f"""An unofficial study guide to **all {len(POSTS)} posts** of the [Google Project Zero blog]({BLOG}) ({first} → {last}). Every post has its own page with a summary, a study checklist, a structured classification (difficulty, platform, component, bug class, technique, CVEs), recommended hands-on practice and the references it cites.

> **Disclaimer.** Not affiliated with Google. Summaries and classifications were written with AI assistance from each post's title, headings and introduction, and may contain mistakes — always read the original post for technical details.
""")
    else:
        out.append(f"""Guia de estudos não oficial de **todos os {len(POSTS)} posts** do [blog do Google Project Zero]({BLOG}) ({first} → {last}). Cada post tem uma página com resumo, checklist de estudo, classificação estruturada (dificuldade, plataforma, componente, classe de bug, técnica, CVEs), prática recomendada e as referências que ele cita.

> **Aviso.** Projeto sem vínculo com o Google. Resumos e classificações foram escritos com auxílio de IA a partir do título, das seções e da introdução de cada post, e podem conter erros — sempre leia o post original para detalhes técnicos.
""")
    out.append("## How to use this guide\n" if en else "## Como usar este guia\n")
    if en:
        out.append(f"""1. **New to exploitation?** Start with the [Foundations track]({page('TRACKS', lang)}#track-foundations), then pick a platform track.
2. **Looking for something specific?** The [topic index]({page('TOPICS', lang)}) filters posts by difficulty, platform, component, bug class, technique and CVE.
3. **On each post page**, tick the checklist as you study, then do the suggested practice from the [practice catalog]({page('PRACTICE', lang)}).
4. **Unknown term?** See the [glossary]({page('GLOSSARY', lang)}). Want to go deeper? See every paper and talk cited in [references]({page('REFERENCES', lang)}).

Difficulty: 🟢 beginner · 🟡 intermediate · 🔴 advanced. Machine-readable data lives in [`data/`](data/) and every page is generated by [`tools/build.py`](tools/build.py).
""")
    else:
        out.append(f"""1. **Começando em exploração?** Comece pela [trilha de Fundamentos]({page('TRACKS', lang)}#track-foundations) e depois escolha uma trilha de plataforma.
2. **Procurando algo específico?** O [índice por tema]({page('TOPICS', lang)}) filtra posts por dificuldade, plataforma, componente, classe de bug, técnica e CVE.
3. **Em cada post**, marque o checklist conforme estuda e depois faça a prática sugerida do [catálogo de prática]({page('PRACTICE', lang)}).
4. **Termo desconhecido?** Veja o [glossário]({page('GLOSSARY', lang)}). Quer se aprofundar? Veja todos os papers e talks citados em [referências]({page('REFERENCES', lang)}).

Dificuldade: 🟢 iniciante · 🟡 intermediário · 🔴 avançado. Os dados estruturados ficam em [`data/`](data/) e todas as páginas são geradas por [`tools/build.py`](tools/build.py).
""")

    out.append("## Learning tracks\n" if en else "## Trilhas de estudo\n")
    for tr in TRACKS:
        out.append(f"- {tr['icon']} [{tr[lang]}]({page('TRACKS', lang)}#track-{tr['id']}) — {tr['desc_' + lang]}")
    out.append("")

    out.append("## Project Zero on GitHub\n" if en else "## Project Zero no GitHub\n")
    out.append((f"The team publishes its fuzzers, research tools and in-the-wild data at **[github.com/googleprojectzero]({ORG})**. The most useful ones for studying the posts:\n"
                if en else
                f"O time publica seus fuzzers, ferramentas de pesquisa e dados de 0-days in-the-wild em **[github.com/googleprojectzero]({ORG})**. Os mais úteis para estudar os posts:\n"))
    out.append("| Repository | What it is | Related posts |" if en else "| Repositório | O que é | Posts relacionados |")
    out.append("|---|---|---|")
    for x in TOOLS:
        rel = ", ".join(plink(BY_ID[i], lang) for i in x["posts"]) or "—"
        out.append(f"| [{x['name']}]({x['url']}) | {x[lang]} | {rel} |")
    out.append("")

    out.append("## Series\n" if en else "## Séries\n")
    for s in SERIES:
        links = ", ".join(plink(BY_ID[i], lang) for i in s["posts"])
        out.append(f'- <a id="series-{s["id"]}"></a>**{s[lang]}**: {links}')
    out.append("")

    out.append("## All posts\n" if en else "## Todos os posts\n")
    years = sorted({p["date"][:4] for p in POSTS})
    out.append(" · ".join(f"[{y}](#{y})" for y in years) + "\n")
    for y in years:
        ps = [p for p in POSTS if p["date"][:4] == y]
        out.append(f"### {y}\n")
        out.append("| Post | Title | Brief description | Level | Link |" if en else "| Post | Título | Descrição breve | Nível | Link |")
        out.append("|---|---|---|:-:|---|")
        for p in ps:
            title = p["title"] if en else p["title_pt"]
            out.append(f"| [post {p['id']:03d}]({post_path(p, lang)}) | {md_escape_cell(title)} | {md_escape_cell(first_sentence(p['summary'][lang]))} | {diff_icon(p)} | [{'original' if en else 'original'}]({p['url']}) |")
        out.append("")
    return "\n".join(out)


def posts_matching(f):
    if f is None:
        return []
    res = []
    for p in POSTS:
        if p["kind"] == "policy":
            continue
        if "platforms" in f and not set(f["platforms"]) & set(p["platforms"]):
            continue
        if "kinds" in f and p["kind"] not in f["kinds"]:
            continue
        others = {k: v for k, v in f.items() if k not in ("platforms", "kinds")}
        if others and not any(set(v) & set(p[k]) for k, v in others.items()):
            continue
        res.append(p)
    return res


def render_tracks(lang):
    en = lang == "en"
    out = [header("TRACKS", lang, "Learning tracks" if en else "Trilhas de estudo")]
    out.append(("Each track has a curated **reading order**, the **practice** to do alongside it and every other related post grouped by difficulty. "
                "Tracks overlap on purpose: a post can appear in more than one.\n")
               if en else
               ("Cada trilha tem uma **ordem de leitura** curada, a **prática** para fazer junto e todos os outros posts relacionados agrupados por dificuldade. "
                "As trilhas se sobrepõem de propósito: um post pode aparecer em mais de uma.\n"))
    for tr in TRACKS:
        out.append(f"- {tr['icon']} [{tr[lang]}](#track-{tr['id']})")
    out.append("")
    for tr in TRACKS:
        out.append(f'<a id="track-{tr["id"]}"></a>\n## {tr["icon"]} {tr[lang]}\n')
        out.append(f"{tr['desc_' + lang]}\n")
        out.append(f"**{'Prerequisites' if en else 'Pré-requisitos'}:** {tr['prereq_' + lang]}\n")
        out.append(f"### {'Reading order' if en else 'Ordem de leitura'}\n")
        for n, pid in enumerate(tr["start"], 1):
            p = BY_ID[pid]
            out.append(f"{n}. {diff_icon(p)} [{p['id']:03d} — {title_of(p, lang)}]({post_path(p, lang)}) — {first_sentence(p['summary'][lang], 120)}")
        out.append("")
        out.append(f"### {'Practice' if en else 'Prática'}\n")
        out += [practice_line(PRACTICE_BY_ID[i], lang, "") for i in tr["practice"]]
        out.append("")
        rest = [p for p in posts_matching(tr["filter"]) if p["id"] not in tr["start"]]
        if rest:
            out.append(f"### {'More posts in this track' if en else 'Mais posts desta trilha'} ({len(rest)})\n")
            for lv in LEVELS:
                ps = [p for p in rest if p["difficulty"] == lv]
                if ps:
                    out.append(f"- **{TAX['difficulty'][lv]['icon']} {label('difficulty', lv, lang)}**: " + ", ".join(plink(p, lang) for p in ps))
            out.append("")
    return "\n".join(out)


def render_topics(lang):
    en = lang == "en"
    out = [header("TOPICS", lang, "Topic index" if en else "Índice por tema")]
    out.append(("Every post classified along several dimensions. Links show the difficulty and number; hover for the title.\n"
                if en else
                "Todos os posts classificados em várias dimensões. Os links mostram dificuldade e número; passe o mouse para ver o título.\n"))
    dims = [("difficulty", "By difficulty", "Por dificuldade"), ("kind", "By type", "Por tipo"),
            ("platforms", "By platform", "Por plataforma"), ("components", "By component", "Por componente"),
            ("bug_classes", "By bug class", "Por classe de bug"), ("techniques", "By technique", "Por técnica")]
    out.append(" · ".join(f"[{e if en else pt}](#{d})" for d, e, pt in dims) + f" · [CVE](#cve)\n")
    for d, e, pt in dims:
        out.append(f'<a id="{d}"></a>\n## {e if en else pt}\n')
        groups = collections.defaultdict(list)
        for p in POSTS:
            vals = p[d] if isinstance(p[d], list) else [p[d]]
            for v in vals:
                groups[v].append(p)
        keys = list(TAX[d].keys())
        if d not in ("difficulty", "kind"):
            keys.sort(key=lambda k: -len(groups[k]))
        for k in keys:
            if not groups[k]:
                continue
            out.append(f'<a id="{topic_anchor(d, k)}"></a>\n### {label(d, k, lang)} ({len(groups[k])})\n')
            out.append(", ".join(plink(p, lang) for p in groups[k]) + "\n")
    out.append('<a id="cve"></a>\n## CVE\n')
    cves = collections.defaultdict(list)
    for p in POSTS:
        for c in p["cves"]:
            cves[c].append(p)
    out.append(f"{len(cves)} CVEs. " + ("Searchable with Ctrl+F.\n" if en else "Use Ctrl+F para buscar.\n"))
    out.append("<details><summary>CVE → posts</summary>\n")
    key = lambda c: tuple(int(x) for x in c[4:].split("-"))
    for c in sorted(cves, key=key):
        out.append(f"- [{c}](https://www.cve.org/CVERecord?id={c}) — " + ", ".join(plink(p, lang) for p in cves[c]))
    out.append("\n</details>\n")
    return "\n".join(out)


def render_practice(lang):
    en = lang == "en"
    out = [header("PRACTICE", lang, "Practice & tools" if en else "Prática e ferramentas")]
    out.append(("A hand-curated catalog of CTFs, labs, courses, readings and tools. Each post page recommends the entries that match its bug class, technique and platform. "
                "Only links that were checked by hand are listed here — the matching is automatic, the catalog is not.\n")
               if en else
               ("Catálogo curado à mão de CTFs, labs, cursos, leituras e ferramentas. Cada post recomenda as entradas que combinam com sua classe de bug, técnica e plataforma. "
                "Só entram links verificados manualmente — a associação é automática, o catálogo não.\n"))
    used = collections.Counter()
    for p in POSTS:
        for x in practice_for(p):
            used[x["id"]] += 1
    types = [("ctf", "CTFs & wargames", "CTFs e wargames"), ("lab", "Labs & exercises", "Labs e exercícios"),
             ("course", "Courses", "Cursos"), ("reading", "Readings", "Leituras"), ("tool", "Tools", "Ferramentas")]
    for ty, e, pt in types:
        xs = [x for x in PRACTICE if x["type"] == ty]
        out.append(f"## {e if en else pt}\n")
        out.append("| Resource | Level | Description | Recommended in |" if en else "| Recurso | Nível | Descrição | Recomendado em |")
        out.append("|---|---|---|:-:|")
        for x in sorted(xs, key=lambda x: LEVELS.index(x["level"])):
            lv = f"{TAX['difficulty'][x['level']]['icon']} {label('difficulty', x['level'], lang)}"
            out.append(f"| [{x['name']}]({x['url']}) | {lv} | {md_escape_cell(x[lang])} | {used[x['id']]} {'posts' if en else 'posts'} |")
        out.append("")
    out.append(f"## {'Project Zero tools' if en else 'Ferramentas do Project Zero'}\n")
    out.append((f"From [github.com/googleprojectzero]({ORG}). Archived repositories still work as references.\n"
                if en else
                f"Do [github.com/googleprojectzero]({ORG}). Repositórios arquivados continuam úteis como referência.\n"))
    out.append("| Repository | What it is | Related posts |" if en else "| Repositório | O que é | Posts relacionados |")
    out.append("|---|---|---|")
    for x in TOOLS:
        rel = ", ".join(plink(BY_ID[i], lang) for i in x["posts"]) or "—"
        out.append(f"| [{x['name']}]({x['url']}) | {x[lang]} | {rel} |")
    out.append("")
    return "\n".join(out)


def render_references(lang):
    en = lang == "en"
    out = [header("REFERENCES", lang, "References cited in the posts" if en else "Referências citadas nos posts")]
    out.append(("Every external paper, talk and write-up linked from the posts (nothing is downloaded), most cited first. "
                "Bug trackers, source code and API docs are left out. Classification is heuristic.\n")
               if en else
               ("Todos os papers, talks e write-ups externos citados nos posts (nada é baixado), dos mais citados para os menos. "
                "Bug trackers, código-fonte e documentação de API ficam de fora. A classificação é heurística.\n"))
    refs = {}
    for p in POSTS:
        for r in p["references"]:
            e = refs.setdefault(r["url"], {"label": r["label"], "kind": r["kind"], "posts": []})
            if p["id"] not in e["posts"]:
                e["posts"].append(p["id"])
    kinds = [("paper", "Papers & articles", "Artigos e papers"), ("talk", "Talks, slides & videos", "Talks, slides e vídeos"),
             ("blog", "External blog posts & write-ups", "Blog posts e write-ups externos"), ("pz", "Project Zero RCAs & material", "RCAs e material do Project Zero")]
    counts = collections.Counter(e["kind"] for e in refs.values())
    out.append(" · ".join(f"[{e if en else pt} ({counts[k]})](#ref-{k})" for k, e, pt in kinds) + "\n")
    for k, e, pt in kinds:
        out.append(f'<a id="ref-{k}"></a>\n## {e if en else pt}\n')
        items = sorted((v | {"url": u} for u, v in refs.items() if v["kind"] == k), key=lambda v: (-len(v["posts"]), v["label"].lower()))
        for v in items:
            host = re.sub(r"^https?://(www\.)?", "", v["url"]).split("/")[0]
            ps = ", ".join(plink(BY_ID[i], lang) for i in v["posts"])
            out.append(f"- [{v['label']}]({v['url']}) <sub>`{host}`</sub> — {ps}")
        out.append("")
    return "\n".join(out)


def render_glossary(lang):
    en = lang == "en"
    out = [header("GLOSSARY", lang, "Glossary" if en else "Glossário")]
    out.append("| Term | Meaning |" if en else "| Termo | Significado |")
    out.append("|---|---|")
    for g in sorted(GLOSSARY, key=lambda g: g["term"].lower()):
        out.append(f"| **{md_escape_cell(g['term'])}** | {md_escape_cell(g[lang])} |")
    out.append("")
    return "\n".join(out)


def main():
    shutil.rmtree(ROOT / "posts", ignore_errors=True)
    for p in POSTS:
        for lang in ("en", "pt"):
            f = ROOT / post_path(p, lang)
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(render_post(p, lang))
    for name, fn in [("README", render_readme), ("TRACKS", render_tracks), ("TOPICS", render_topics),
                     ("PRACTICE", render_practice), ("REFERENCES", render_references), ("GLOSSARY", render_glossary)]:
        for lang in ("en", "pt"):
            (ROOT / page(name, lang)).write_text(fn(lang))
    print(f"{len(POSTS)} posts x 2 languages + 12 pages")


if __name__ == "__main__":
    main()
