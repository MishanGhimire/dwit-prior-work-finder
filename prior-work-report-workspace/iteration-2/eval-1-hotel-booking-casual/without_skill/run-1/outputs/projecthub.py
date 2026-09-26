"""Load the ProjectHub MariaDB dump into an in-memory SQLite DB (no MySQL needed).

Usage:  from projecthub import load; db = load(); db.execute("SELECT ... FROM p")
View `p` = one row per project with type, year, tags joined in.
"""
import re
import sqlite3

DUMP = r"D:\RAG\sql\projecthub26maydump.sql"
TOK = re.compile(r"\(|\)|'((?:[^'\\]|\\.)*)'|(NULL)|(-?\d+(?:\.\d+)?)", re.S)
UNESC = re.compile(r"\\(.)", re.S)
ESC = {"0": "\0", "b": "\b", "n": "\n", "r": "\r", "t": "\t", "Z": "\x1a"}


def rows(values):
    """Parse the tuple list after VALUES (mysqldump backslash escaping)."""
    out = []
    for m in TOK.finditer(values):
        t = m.group()
        if t == "(":
            row = []
        elif t == ")":
            out.append(row)
        elif m.group(1) is not None:
            row.append(UNESC.sub(lambda e: ESC.get(e.group(1), e.group(1)), m.group(1)))
        elif m.group(2):
            row.append(None)
        else:
            row.append(float(t) if "." in t else int(t))
    return out


def load():
    sql = open(DUMP, encoding="utf-8").read()
    db = sqlite3.connect(":memory:")
    cols = {}
    for m in re.finditer(r"CREATE TABLE `(\w+)` \((.*?)\n\) ENGINE", sql, re.S):
        cols[m[1]] = re.findall(r"^\s*`(\w+)`", m[2], re.M)
        db.execute(f"CREATE TABLE {m[1]} ({', '.join(cols[m[1]])})")
    for m in re.finditer(r"INSERT INTO `(\w+)` VALUES\n(.*?);\n", sql, re.S):
        data = rows(m[2])
        n = len(cols[m[1]])
        assert all(len(r) == n for r in data), f"column mismatch in {m[1]}"
        db.executemany(f"INSERT INTO {m[1]} VALUES ({','.join('?' * n)})", data)
    db.execute("""
        CREATE VIEW p AS
        SELECT pr.id, pr.title, pr.abstract, pr.semester, pt.name AS type,
               pr.content_path, pr.download_counts, pr.slug,
               COALESCE(
                 (SELECT MAX(g.years) FROM author_project ap
                    JOIN authors a ON a.id = ap.author_id
                    JOIN graduation_years g ON g.id = a.graduation_id
                   WHERE ap.project_id = pr.id), '') AS grad_year,
               (SELECT GROUP_CONCAT(DISTINCT s.stream) FROM author_project ap
                    JOIN authors a ON a.id = ap.author_id
                    JOIN streams s ON s.id = a.stream_id
                   WHERE ap.project_id = pr.id) AS stream,
               (SELECT GROUP_CONCAT(TRIM(t.name), '; ') FROM project_tag x
                    JOIN tags t ON t.id = x.tag_id
                   WHERE x.project_id = pr.id) AS tags
          FROM projects pr JOIN project_types pt ON pt.id = pr.project_type_id
    """)
    return db


if __name__ == "__main__":  # self-check: row counts match the dump's AUTO_INCREMENT scale
    db = load()
    n = db.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
    assert 500 < n < 644, n
    assert db.execute("SELECT COUNT(*) FROM p").fetchone()[0] == n
    print("projects:", n)
