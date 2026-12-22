#!/usr/bin/env python3
"""Generate a compact map of the Docusaurus docs, without any LLM or packages.

The map is a GENERATED artifact: do not commit or edit it. It is keyed to the
git state (HEAD + working tree). Reviewers read it instead of re-reading pages
to work out navigation, click depth, links and metadata.

Usage:
  docmap.py [ROOT] [--out .codemap/DOCMAP.md] [--files] [--if-stale]
            [--checklist .agents/skills/docs-personas/references/question-checklist.md] [--quiet]

  --if-stale   exit quickly if the existing map matches HEAD + worktree state
  --files      also list one line per page

Click depth follows the persona test rubric: from a section's landing page,
one hop is a card or sidebar item (category to its children) or a link inside
a page. Persona start sections are read from the "Starts at:" lines of the
checklist (the first backticked docs/ path).
"""
import argparse, hashlib, json, os, re, subprocess, time
from collections import defaultdict, deque

DOCS = "docs"
RELEASE_NOTES = ("new-features", "release-changelogs", "migration-notes")
EXTS = (".md", ".mdx")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
EXPLICIT_ID = re.compile(r"\{#([^}]+)\}\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
BOILERPLATE = re.compile(r"(a New Feature in iDempiere|^\*\*|^In ticket|^Objective of the ticket|IDEMPIERE-\d+\s*$)", re.I)
PLACEHOLDER = re.compile(r"(TODO|further completed|future chapter|still open work|will be extended)", re.I)
FACTS = {
    "Stable or dev version": re.compile(r"(iDempiere\s*(?:version\s*)?\d{1,2}\b[^.\n]{0,40}\b(stable|dev(?:elopment)?\s*build|maintained|released)"
                                       r"|\b(?:a\.k\.a\.?\s*)?1\d\s+(?:Dev(?:elopment)?\s+Build|Stable)\b|(?:URL|version)\s+is\s+for\s+1\d\b"
                                       r"|(?:target|upgrade to|for example,?)\s+iDempiere\s+1\d\b)", re.I),
    "PostgreSQL version": re.compile(r"(postgres(?:ql)?\s*(?:version\s*)?(?:>=|=>|>|≥)?\s*\(?\s*(?:>=\s*)?\d{1,2}\b|postgres:\d{1,2})", re.I),
    "Java version": re.compile(r"(JavaSE-\d+|(?:Open)?JDK\s*\d{2}\b|Java\s+\d{2}\b)", re.I),
    "Docker tag, branch or build pin": re.compile(r"(idempiere:\d+-\w+|\brelease-\d{1,2}\b|job/iDempiere\d+|\b\d+\.\d+\.\d+-SNAPSHOT\b|idempiere-\d+\.\d+\b)", re.I),
}


def git(root, *args):
    try:
        return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return ""


def state_key(root):
    head = git(root, "rev-parse", "--short", "HEAD") or "nogit"
    dirty = hashlib.sha1(git(root, "status", "--porcelain", "--", DOCS).encode()).hexdigest()[:8]
    return head, dirty


def strip_prefix(name):
    return re.sub(r"^\d+[-_.]", "", name)


def slugify(text):
    """Close to github-slugger, which Docusaurus uses for heading anchors."""
    text = re.sub(r"<[^>]+>|`|\*\*|__", "", text).strip().lower()
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s", "-", text)


def frontmatter(text):
    meta, body = {}, text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                m = re.match(r"^(\w[\w-]*)\s*:\s*(.*)$", line)
                if m:
                    meta[m.group(1)] = m.group(2).strip().strip("'\"")
            body = text[end + 4:]
    return meta, body


def parse_page(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8", errors="replace") as f:
        text = f.read()
    meta, body = frontmatter(text)
    lines, headings, links, anchors, h1 = body.splitlines(), [], [], set(), 0
    in_code, seen = False, defaultdict(int)
    for n, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = HEADING.match(line)
        if m:
            level, title = len(m.group(1)), m.group(2)
            ex = EXPLICIT_ID.search(title)
            if ex:
                anchor = ex.group(1)
                title = EXPLICIT_ID.sub("", title).strip()
            else:
                base = slugify(title)
                anchor = base if not seen[base] else f"{base}-{seen[base]}"
                seen[base] += 1
            anchors.add(anchor)
            headings.append((level, title))
            h1 += level == 1
        for target in LINK.findall(line):
            links.append((n, target))
    for m in re.finditer(r"<a\s+(?:name|id)=[\"']([^\"']+)", body):
        anchors.add(m.group(1))
    title = next((t for lvl, t in headings if lvl == 1), None) or meta.get("title") or os.path.basename(rel)
    words = len(re.findall(r"\w+", re.sub(r"```.*?```", "", body, flags=re.S)))
    return dict(meta=meta, title=title, words=words, links=links, anchors=anchors, h1=h1,
                lines=text.splitlines(), offset=text[:len(text) - len(body)].count("\n"))


def permalink(rel, meta):
    path = rel[len(DOCS) + 1:]
    folder, name = os.path.split(os.path.splitext(path)[0])
    folder = "/".join(strip_prefix(p) for p in folder.split("/") if p)
    slug = meta.get("slug")
    if slug:
        return "/docs" + (slug if slug.startswith("/") else "/" + "/".join(filter(None, [folder, slug])))
    doc_id = meta.get("id") or strip_prefix(name)
    if doc_id.lower() in ("index", "readme") or doc_id == os.path.basename(folder):
        return "/docs/" + folder if folder else "/docs"
    return "/docs/" + "/".join(filter(None, [folder, doc_id]))


def build(root):
    files = [p for p in git(root, "ls-files", "-co", "--exclude-standard", "--", DOCS).splitlines()
             if p.endswith(EXTS) and "/_" not in "/" + p[len(DOCS):] and os.path.isfile(os.path.join(root, p))]
    pages = {p: parse_page(root, p) for p in sorted(files)}
    by_url = {}
    for p, d in pages.items():
        d["url"] = permalink(p, d["meta"])
        by_url[d["url"].rstrip("/").lower()] = p
    cats = {}
    for d, _, fs in os.walk(os.path.join(root, DOCS)):
        rel = os.path.relpath(d, root)
        if any(part.startswith("_") for part in rel.split("/")[1:]):
            continue
        info = {}
        if "_category_.json" in fs:
            try:
                info = json.load(open(os.path.join(d, "_category_.json"), encoding="utf-8"))
            except Exception:
                info = {"label": "(invalid _category_.json)"}
        cats[rel] = info
        link = info.get("link") or {}
        if link.get("type") == "generated-index":
            slug = link.get("slug") or "/category/" + slugify(info.get("label", os.path.basename(d)))
            by_url[("/docs" + slug).rstrip("/").lower()] = rel + "/"
    return pages, by_url, cats


def children(folder, pages, cats):
    """Direct sidebar items of a folder, in autogenerated order."""
    items = []
    for p, d in pages.items():
        if os.path.dirname(p) == folder:
            pos = d["meta"].get("sidebar_position")
            items.append((float(pos) if pos not in (None, "") else None, os.path.basename(p), p))
    for c, info in cats.items():
        if os.path.dirname(c) == folder and c != folder and any(q.startswith(c + "/") for q in pages):
            pos = info.get("position")
            items.append((float(pos) if pos is not None else None, os.path.basename(c), c + "/"))
    items.sort(key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0, x[1].lower()))
    return items


def landing(folder, pages, cats):
    """The page a category card opens: a linked doc, or the generated index (the folder itself)."""
    link = cats.get(folder, {}).get("link") or {}
    if link.get("type") == "doc" and link.get("id"):
        for p in pages:
            if p.startswith(folder + "/") and os.path.splitext(p[len(DOCS) + 1:])[0].endswith(link["id"].split("/")[-1]):
                return p
    return folder + "/"


def resolve(src, target, pages, by_url):
    if re.match(r"^[a-z]+:", target) or target.startswith("//"):
        return None, None, "external"
    path, _, anchor = target.partition("#")
    if not path:
        return src, anchor, "ok"
    if path.startswith("/"):
        if not path.startswith("/docs"):
            return None, anchor, "site"
        key = re.sub(r"\.mdx?$", "", path).rstrip("/").lower()
        p = by_url.get(key)
        return (p, anchor, "ok") if p else (None, anchor, "missing")
    cand = os.path.normpath(os.path.join(os.path.dirname(src), path))
    for c in (cand, cand + ".md", cand + ".mdx", cand + "/index.md", cand + "/README.md"):
        if c in pages:
            return c, anchor, "ok"
    if os.path.splitext(path)[1] in EXTS or not os.path.splitext(path)[1]:
        return None, anchor, "missing"
    return None, anchor, "asset"


def graph(pages, by_url, cats):
    edges, broken, anchors_bad = defaultdict(set), [], []
    for p, d in pages.items():
        for n, t in d["links"]:
            tgt, anchor, kind = resolve(p, t, pages, by_url)
            if kind == "missing":
                broken.append((p, n + d["offset"], t))
            elif kind == "ok" and tgt:
                if tgt != p:
                    edges[p].add(tgt)
                if anchor and tgt in pages and anchor not in pages[tgt]["anchors"]:
                    anchors_bad.append((p, n + d["offset"], t))
    return edges, broken, anchors_bad


def nav_edges(pages, cats, links):
    """Clicks a reader can make: category cards, the sidebar, and links inside pages.

    From any page or index, the sidebar shows the top-level items and the items of
    every folder on the path to the current page, so each of those is one click."""
    item_node = lambda item: landing(item.rstrip("/"), pages, cats) if item.endswith("/") else item
    kids = {f: [item_node(i) for _, _, i in children(f, pages, cats)] for f in cats}
    top = kids.get(DOCS, [])
    nav = defaultdict(set)
    for node in list(pages) + [f + "/" for f in cats]:
        folder = node.rstrip("/") if node.endswith("/") else os.path.dirname(node)
        nav[node].update(top)
        f = folder
        while f.startswith(DOCS):
            nav[node].update(kids.get(f, []))
            f = os.path.dirname(f)
        nav[node] |= links.get(node, set())
        nav[node].discard(node)
    for folder in cats:
        own = landing(folder, pages, cats)
        if own != folder + "/":
            nav[own] |= nav[folder + "/"]
    return nav


def depths(start, edges):
    dist, q = {start: 0}, deque([start])
    while q:
        v = q.popleft()
        for w in edges.get(v, ()):
            if w not in dist:
                dist[w] = dist[v] + 1
                q.append(w)
    return dist


def section(p):
    parts = p.rstrip("/").split("/") if p.endswith("/") else p.split("/")
    if p.endswith("/"):
        return parts[1] if len(parts) > 1 else "(top level)"
    return parts[1] if len(parts) > 2 else "(top level)"


def persona_starts(root, checklist, pages, cats):
    path = os.path.join(root, checklist)
    if not os.path.exists(path):
        return []
    starts, name = [], None
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            name = line[3:].strip()
        m = re.match(r"^Starts at:.*?`(docs/[^`]+)`", line)
        if m and name:
            target = m.group(1).rstrip("/")
            node = target if target in pages else (landing(target, pages, cats) if target in cats else None)
            if node:
                starts.append((name, node))
    return starts


def render(root, pages, cats, edges, nav, broken, anchors_bad, starts, show_files):
    head, dirty = state_key(root)
    is_rn = lambda p: section(p) in RELEASE_NOTES
    L = [f"<!-- generated by docmap.py; DO NOT COMMIT; head={head} dirty={dirty} -->",
         f"# DOCMAP  (head {head}, docs {dirty}, {time.strftime('%Y-%m-%d %H:%M')})",
         f"{len(pages)} pages, {sum(d['words'] for d in pages.values())} words. "
         f"Release notes ({', '.join(RELEASE_NOTES)}): {sum(map(is_rn, pages))} pages. Generated: regenerate, do not edit.", ""]

    L.append("## Sidebar (position, label, pages, words, landing)")
    def tree(folder, depth):
        for pos, name, item in children(folder, pages, cats):
            p = "" if pos is None else f"{pos:g}"
            if item.endswith("/"):
                c = item.rstrip("/")
                sub = [q for q in pages if q.startswith(c + "/")]
                label = cats.get(c, {}).get("label", name)
                land = landing(c, pages, cats)
                kind = "generated index" if land.endswith("/") else land[len(DOCS) + 1:]
                L.append(f"{'  ' * depth}- [{p or '-'}] {label}/ | {len(sub)} | {sum(pages[q]['words'] for q in sub)} | {kind}")
                if depth < 1 and section(c + "/x") not in RELEASE_NOTES:
                    tree(c, depth + 1)
            else:
                L.append(f"{'  ' * depth}- [{p or '-'}] {pages[item]['title']} | {item[len(DOCS) + 1:]} | {pages[item]['words']}w")
    tree(DOCS, 0)

    if starts:
        L += ["", "## Reach from each persona start",
              "Clicks: category cards, sidebar items and in-page links. Own = the start section. "
              "Rubric: an answer only in another persona's start section is 🔀, only in release notes (RN) is 🟡. "
              "Sections that are no persona's start (for example Translation and localization) are neither.",
              "| Persona | Start | own pages | own ≤2 | own 3 | own 4+ | other sections ≤2 | RN ≤2 |",
              "|---|---|---|---|---|---|---|---|"]
        for name, node in starts:
            dist = depths(node, nav)
            own_sec = section(node if not node.endswith("/") else node + "x")
            own = [p for p in pages if section(p) == own_sec]
            k = lambda p: dist.get(p, 99)
            other = [p for p in pages if section(p) != own_sec and not is_rn(p) and k(p) <= 2]
            rn = [p for p in pages if is_rn(p) and k(p) <= 2]
            if len(own) <= 6:
                name = f"{name} (own: {', '.join(os.path.basename(p) for p in own)})"
            L.append(f"| {name} | {node[len(DOCS) + 1:] or node} | {len(own)} | {sum(k(p) <= 2 for p in own)} | "
                     f"{sum(k(p) == 3 for p in own)} | {sum(4 <= k(p) < 99 for p in own)} | {len(other)} | {len(rn)} |")
        deep = {}
        for name, node in starts:
            dist = depths(node, nav)
            own_sec = section(node if not node.endswith("/") else node + "x")
            for p in pages:
                if section(p) == own_sec and dist.get(p, 99) >= 3 and not is_rn(p):
                    deep[p] = dist.get(p, 99)
        if deep:
            L += ["", f"Own-section pages 3 or more clicks from their start: {len(deep)}. Every other page in a persona's own section is within 2 clicks."]
            L += [f"- {p[len(DOCS) + 1:]} ({'unreachable' if d == 99 else d})" for p, d in sorted(deep.items())[:15]]

    L += ["", "## Links between sections (from row to column, in-page links only)"]
    cross = defaultdict(int)
    for p, outs in edges.items():
        if p.endswith("/") or p not in pages:
            continue
        for t in outs:
            if (t in pages or t.endswith("/")) and section(p) != section(t):
                cross[(section(p), section(t))] += 1
    secs = sorted({section(p) for p in pages})
    L.append("| from \\ to | " + " | ".join(s[:12] for s in secs) + " |")
    L.append("|---" * (len(secs) + 1) + "|")
    for a in secs:
        L.append(f"| {a[:16]} | " + " | ".join(str(cross.get((a, b), "")) for b in secs) + " |")

    hosts = defaultdict(lambda: [0, set()])
    for p, d in pages.items():
        if is_rn(p):
            continue
        for _, t in d["links"]:
            m = re.match(r"https?://([^/]+)(/[^/#?]*)?", t)
            if m and not re.search(r"atlassian|github\.com/idempiere/idempiere/(pull|commit)", t):
                key = m.group(1) + (m.group(2) or "")
                hosts[key][0] += 1
                hosts[key][1].add(section(p))
    L += ["", "## External documentation linked outside release notes (host/first path: links, sections)"]
    L += [f"- {h} | {c} | {', '.join(sorted(secs))}" for h, (c, secs) in sorted(hosts.items(), key=lambda x: -x[1][0])[:15]]

    inbound = defaultdict(int)
    for p, outs in edges.items():
        if p in pages:
            for t in outs:
                inbound[t] += 1
    orphans = [p for p in pages if not inbound[p] and not is_rn(p)]
    L += ["", f"## Pages outside release notes that no page links to: {len(orphans)} (reachable only from the sidebar)"]
    L += [f"- {p[len(DOCS) + 1:]}" for p in orphans[:25]] + ([f"- ... {len(orphans) - 25} more"] if len(orphans) > 25 else [])

    no_desc = [p for p, d in pages.items() if not d["meta"].get("description")]
    weak = [p for p, d in pages.items() if d["meta"].get("description") and
            (BOILERPLATE.search(d["meta"]["description"]) or d["meta"]["description"].strip(" .").lower() == d["title"].strip(" .").lower())]
    short = [p for p, d in pages.items() if d["words"] < 150 and not is_rn(p)]
    L += ["", "## Metadata and page quality",
          f"- Pages without description: {len(no_desc)}" + (": " + ", ".join(p[len(DOCS) + 1:] for p in no_desc[:8]) if no_desc else ""),
          f"- Boilerplate or title-only descriptions: {len(weak)} (release notes {sum(map(is_rn, weak))})",
          f"- Pages under 150 words outside release notes: {len(short)}" + (": " + ", ".join(p[len(DOCS) + 1:] for p in short[:10]) if short else ""),
          f"- Pages with more than one # heading: " + (", ".join(p[len(DOCS) + 1:] for p, d in pages.items() if d["h1"] > 1) or "none")]
    ph = [(p, i + 1, l.strip()) for p, d in pages.items() if not is_rn(p)
          for i, l in enumerate(d["lines"]) if PLACEHOLDER.search(l)]
    L.append(f"- Placeholders and TODOs outside release notes: {len(ph)}")
    L += [f"  - {p[len(DOCS) + 1:]}:{n} {t[:90]}" for p, n, t in ph[:12]]

    L += ["", "## Structure checks"]
    dup = defaultdict(list)
    for p, d in pages.items():
        if d["meta"].get("sidebar_position"):
            dup[(os.path.dirname(p), d["meta"]["sidebar_position"])].append(os.path.basename(p))
    dups = [(f, pos, names) for (f, pos), names in dup.items() if len(names) > 1 and section(f + "/x") not in RELEASE_NOTES]
    L.append(f"- Duplicate sidebar_position outside release notes: {len(dups)}")
    L += [f"  - {f[len(DOCS) + 1:]} position {pos}: {', '.join(n)}" for f, pos, n in dups[:15]]
    nopos = [p for p, d in pages.items() if not d["meta"].get("sidebar_position") and not is_rn(p)]
    L.append(f"- Pages without sidebar_position outside release notes: {len(nopos)}" + (": " + ", ".join(p[len(DOCS) + 1:] for p in nopos[:8]) if nopos else ""))
    L.append(f"- Links to missing pages: {len(broken)}")
    L += [f"  - {p[len(DOCS) + 1:]}:{n} -> {t}" for p, n, t in broken[:15]]
    L.append(f"- Links to missing anchors: {len(anchors_bad)}")
    L += [f"  - {p[len(DOCS) + 1:]}:{n} -> {t}" for p, n, t in anchors_bad[:15]]

    L += ["", "## Facts index (lines outside release notes that state a version; compare for contradictions)"]
    for fact, rx in FACTS.items():
        hits = [(p, i + 1, l.strip()) for p, d in pages.items() if not is_rn(p)
                for i, l in enumerate(d["lines"]) if rx.search(l)]
        rn = sum(1 for p, d in pages.items() if is_rn(p) for l in d["lines"] if rx.search(l))
        values = sorted({rx.search(t).group(0).strip() for _, _, t in hits}, key=str.lower)
        L.append(f"### {fact}: {len(hits)} lines, values: {', '.join(values[:12]) or '-'} (release notes: {rn} lines)")
        L += [f"- {p[len(DOCS) + 1:]}:{n} {t[:110]}" for p, n, t in hits[:12]]
        if len(hits) > 12:
            L.append(f"- ... {len(hits) - 12} more")

    if show_files:
        L += ["", "## Pages (path | title | words | position | in/out | description)"]
        for p, d in pages.items():
            if is_rn(p):
                continue
            L.append(f"{p[len(DOCS) + 1:]} | {d['title']} | {d['words']} | {d['meta'].get('sidebar_position', '-')} | "
                     f"{inbound[p]}/{len(edges.get(p, ()))} | {d['meta'].get('description', '-')[:80]}")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--out", default=".codemap/DOCMAP.md")
    ap.add_argument("--checklist", default=".agents/skills/docs-personas/references/question-checklist.md")
    ap.add_argument("--files", action="store_true")
    ap.add_argument("--if-stale", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    out = a.out if os.path.isabs(a.out) else os.path.join(root, a.out)
    head, dirty = state_key(root)
    if a.if_stale and os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            if f"head={head} dirty={dirty}" in f.readline():
                if not a.quiet:
                    print(f"docmap up to date ({head})")
                return
    pages, by_url, cats = build(root)
    edges, broken, anchors_bad = graph(pages, by_url, cats)
    nav = nav_edges(pages, cats, edges)
    starts = persona_starts(root, a.checklist, pages, cats)
    text = render(root, pages, cats, edges, nav, broken, anchors_bad, starts, a.files)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out + ".tmp", "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(out + ".tmp", out)
    gi = git(root, "rev-parse", "--git-path", "info/exclude")
    if gi:
        gi = gi if os.path.isabs(gi) else os.path.join(root, gi)
        rel = os.path.relpath(os.path.dirname(out), root)
        cur = open(gi).read() if os.path.exists(gi) else ""
        if f"/{rel}/" not in cur:
            os.makedirs(os.path.dirname(gi), exist_ok=True)
            with open(gi, "a") as f:
                f.write(f"\n/{rel}/\n")
    if not a.quiet:
        print(f"wrote {os.path.relpath(out, root)}: {len(pages)} pages, {len(text) // 4} tokens approx")


if __name__ == "__main__":
    main()
