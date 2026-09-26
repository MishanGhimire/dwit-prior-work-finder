"""Needs the db container: MySQL records must match what the skill's dump parser reads. Prints ok."""
from app.archive import projects, query
from app.config import DUMP_PATH
from search_projects import load  # on sys.path via app.archive

rows = projects()
assert len(rows) == 620, len(rows)
assert len({p["canonical_id"] for p in rows}) == 581
assert query("SELECT COUNT(*) n FROM project_meta WHERE year IS NULL")[0]["n"] == 0

dump = {p["id"]: p for p in load(DUMP_PATH)}
for p in rows:
    d = dump[p["id"]]
    for f in ("title", "abstract", "type", "year", "tags", "authors", "stream"):
        assert p[f] == d[f], (p["id"], f, p[f], d[f])

# Duplicate uploads fold onto the lowest id with the same title and year.
for p in rows:
    c = next(q for q in rows if q["id"] == p["canonical_id"])
    assert c["title"].lower() == p["title"].lower() and c["year"] == p["year"] and c["id"] <= p["id"]
assert not any("@" in a for p in rows for a in p["authors"])
print("ok")
