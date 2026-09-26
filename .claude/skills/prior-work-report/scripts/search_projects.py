"""Search the ProjectHub MariaDB dump for past projects related to a proposal.

Reads the .sql dump directly (no database server) and ranks projects with BM25
over title (x3), tags (x2) and abstract. Query words of 5+ letters also match
longer words that start with them, so "detect" hits detection/detector.

  python search_projects.py DUMP.sql "fake news misinform rumor detect nepali" [--top 25]
                            [--from 2019] [--to 2024] [--type final] [--stream bca]
  python search_projects.py DUMP.sql --ids 12,45
"""
import argparse
import math
import re
import sys
from collections import Counter

# ponytail: lexical BM25 + prefix matching stands in for Pinecone semantic search;
# swap in the real retriever once the pipeline exists.

TOK = re.compile(r"\s*(?:'((?:[^'\\]|\\.)*)'|(NULL)|([^,()'\s;]+)|([(),;]))", re.S)
ESC = {"n": "\n", "r": "\r", "t": "\t", "0": "\0", "Z": "\x1a"}
STOP = set("""a an and are as at be been by can for from has have in into is it its of on
or our such than that the their them then there these they this those to was we were
which will with using use used based""".split())


def table(sql, name):
    """Rows of one table as dicts, column names taken from its CREATE TABLE."""
    create = re.search(r"CREATE TABLE `%s` \((.*?)\n\)" % name, sql, re.S)
    if not create:
        return []
    cols = re.findall(r"^\s+`(\w+)`", create.group(1), re.M)
    out = []
    for hit in re.finditer(r"INSERT INTO `%s` VALUES" % name, sql):
        pos = hit.end()
        while True:
            m = TOK.match(sql, pos)
            pos = m.end()
            s, null, bare, p = m.groups()
            if p == "(":
                row = []
            elif p == ")":
                out.append(dict(zip(cols, row)))
            elif p == ";":
                break
            elif s is not None:
                row.append(re.sub(r"\\(.)", lambda e: ESC.get(e.group(1), e.group(1)), s, flags=re.S))
            elif bare is not None:
                row.append(bare)
            elif null:
                row.append(None)
    return out


def load(path):
    sql = open(path, encoding="utf-8", errors="replace").read()
    types = {t["id"]: t["name"] for t in table(sql, "project_types")}
    tag_names = {t["id"]: t["name"] for t in table(sql, "tags")}
    tags_of = {}
    for pt in table(sql, "project_tag"):
        tags_of.setdefault(pt["project_id"], []).append(tag_names.get(pt["tag_id"], ""))
    streams = {s["id"]: s["stream"] for s in table(sql, "streams")}
    authors = {a["id"]: a for a in table(sql, "authors")}
    authors_of = {}
    for pa in table(sql, "author_project"):
        if pa["author_id"] in authors:
            authors_of.setdefault(pa["project_id"], []).append(authors[pa["author_id"]])
    projects = []
    for p in table(sql, "projects"):
        # Year from the upload path; it matches the authors' graduation year for every record.
        year = re.search(r"(?<!\d)20[0-3]\d(?!\d)", p["content_path"] or "")
        au = authors_of.get(p["id"], [])
        tags = {}
        for t in ",".join(tags_of.get(p["id"], [])).split(","):
            t = " ".join(t.split())
            tags.setdefault(t.lower(), t)
        tags.pop("", None)
        projects.append({
            "id": int(p["id"]),
            "title": " ".join(p["title"].split()),
            "abstract": " ".join((p["abstract"] or "").split()),
            "type": types.get(p["project_type_id"], "?"),
            "semester": p["semester"],
            "year": int(year.group()) if year else None,
            "tags": list(tags.values()),
            # Names only: emails and roll numbers in `authors` are private. Some records repeat an author.
            "authors": list(dict.fromkeys(" ".join(f"{a['firstname']} {a['lastname']}".split()) for a in au)),
            "stream": "/".join(sorted({streams.get(a["stream_id"], "?") for a in au})) or "?",
        })
    return projects


def terms(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP or len(w) < 2:
            continue
        if len(w) > 4 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        out.append(w)
    return out


def search(projects, query, k1=1.5, b=0.75):
    """BM25 scores as [(index into projects, score)], best first, plus query terms that matched nothing."""
    docs = [Counter(terms(" ".join([p["title"]] * 3 + p["tags"] * 2 + [p["abstract"]]))) for p in projects]
    lens = [sum(d.values()) for d in docs]
    avg = sum(lens) / len(lens)
    vocab = {}
    for i, d in enumerate(docs):
        for t in d:
            vocab.setdefault(t, set()).add(i)
    scores, missing = Counter(), []
    for q in dict.fromkeys(terms(query)):
        hits = [t for t in vocab if t == q or (len(q) >= 5 and t.startswith(q))]
        if not hits:
            missing.append(q)
            continue
        ids = set().union(*(vocab[t] for t in hits))
        idf = math.log(1 + (len(docs) - len(ids) + 0.5) / (len(ids) + 0.5))
        for i in ids:
            tf = sum(docs[i][t] for t in hits)
            scores[i] += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * lens[i] / avg))
    return scores.most_common(), missing


def show(p, score=None):
    head = f"#{p['id']} | {p['year'] or '?'} | {p['stream']} | {p['type']} | sem {p['semester']}"
    if score is not None:
        head += f" | score {score:.1f}"
    abstract = p["abstract"] if len(p["abstract"].split()) >= 5 else "(none, title only)"
    print(f"{head}\n{p['title']}\nauthors: {', '.join(p['authors']) or '-'}\n"
          f"tags: {', '.join(p['tags']) or '-'}\nabstract: {abstract}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dump", help="path to the ProjectHub .sql dump")
    ap.add_argument("query", nargs="?", default="", help="search words; include synonyms and variants")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--from", dest="start", type=int, help="earliest project year")
    ap.add_argument("--to", dest="end", type=int, help="latest project year")
    ap.add_argument("--type", help="keep project types containing this text, e.g. final")
    ap.add_argument("--stream", help="keep projects whose stream contains this text: csit or bca")
    ap.add_argument("--ids", help="comma-separated project IDs to show in full")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    projects = load(a.dump)

    if a.ids:
        by_id = {p["id"]: p for p in projects}
        for i in (int(x) for x in a.ids.split(",")):
            show(by_id[i]) if i in by_id else print(f"#{i}: not in the archive\n")
        return
    if not a.query:
        ap.error("give a query or --ids")

    pool = [p for p in projects
            if (a.start is None or (p["year"] or 0) >= a.start)
            and (a.end is None or (p["year"] or 9999) <= a.end)
            and (not a.type or a.type.lower() in p["type"].lower())
            and (not a.stream or a.stream.lower() in p["stream"].lower())]
    if not pool:
        sys.exit("No projects match those filters.")
    ranked, missing = search(pool, a.query)
    years = [p["year"] for p in pool if p["year"]]
    print(f"{len(pool)} projects searched ({min(years)}-{max(years)}); terms: {' '.join(dict.fromkeys(terms(a.query)))}")
    if missing:
        print("no matches for: " + ", ".join(missing))
    print(f"showing {min(a.top, len(ranked))} of {len(ranked)} matching projects\n")
    for i, s in ranked[:a.top]:
        show(pool[i], s)


if __name__ == "__main__":
    main()
