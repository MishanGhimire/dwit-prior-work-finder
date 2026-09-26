"""Project records from MySQL, shaped like the skill's search_projects.load() so its checker works on them."""
import os
import sys
from functools import lru_cache

import pymysql

from app.config import MYSQL, SKILL_DIR

sys.path.insert(0, os.path.join(SKILL_DIR, "scripts"))
from check_report import check  # noqa: E402,F401  (re-exported for generate.py)
from search_projects import search as bm25  # noqa: E402,F401  (baseline for eval)


def connect():
    return pymysql.connect(**MYSQL, charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor)


def query(sql, args=()):
    with connect() as con, con.cursor() as cur:
        cur.execute(sql, args)
        return cur.fetchall()


# ponytail: whole archive cached in memory (~600 rows); restart the api after re-importing the dump.
@lru_cache(maxsize=1)
def projects():
    tags_of, authors_of, dups = {}, {}, {}
    for r in query("SELECT pt.project_id, t.name FROM project_tag pt JOIN tags t ON t.id = pt.tag_id ORDER BY pt.id"):
        tags_of.setdefault(r["project_id"], []).append(r["name"])
    # Names and stream only: authors.email and roll_number are private and never selected.
    for r in query("SELECT ap.project_id, a.firstname, a.lastname, s.stream FROM author_project ap "
                   "JOIN authors a ON a.id = ap.author_id LEFT JOIN streams s ON s.id = a.stream_id ORDER BY ap.id"):
        authors_of.setdefault(r["project_id"], []).append(r)
    rows = query("SELECT m.id, m.canonical_id, m.title, m.abstract, m.semester, m.year, t.name AS type "
                 "FROM project_meta m JOIN project_types t ON t.id = m.project_type_id ORDER BY m.id")
    for r in rows:
        dups.setdefault(r["canonical_id"], []).append(r["id"])
    out = []
    for r in rows:
        tags = {}
        for t in ",".join(tags_of.get(r["id"], [])).split(","):
            t = " ".join(t.split())
            tags.setdefault(t.lower(), t)
        tags.pop("", None)
        au = authors_of.get(r["id"], [])
        out.append({
            "id": r["id"],
            "canonical_id": r["canonical_id"],
            "duplicates": [i for i in dups[r["canonical_id"]] if i != r["id"]],
            "title": " ".join(r["title"].split()),
            "abstract": " ".join((r["abstract"] or "").split()),
            "type": r["type"],
            "semester": r["semester"],
            "year": r["year"],
            "tags": list(tags.values()),
            "authors": list(dict.fromkeys(" ".join(f"{a['firstname']} {a['lastname']}".split()) for a in au)),
            "stream": "/".join(sorted({a["stream"] or "?" for a in au})) or "?",
        })
    return out


@lru_cache(maxsize=1)
def by_id():
    return {p["id"]: p for p in projects()}


def title_only(p):
    return len(p["abstract"].split()) < 5
